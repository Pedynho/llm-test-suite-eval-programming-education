"""Gera as suites de teste com os LLMs. UNICO script que chama API paga.

Uso (na raiz do projeto, com .venv ativo e chaves no .env):
    python 01_gerar_suites.py --execucoes 3 --simular   # so conta as chamadas
    python 01_gerar_suites.py --execucoes 3             # gera de verdade

Para cada (exercicio, modelo, execucao):
  - suites_geradas/<exercicio>/<modelo>/runN.py     codigo extraido da resposta
  - respostas_brutas/<exercicio>/<modelo>/runN.json resposta completa da API
  - uma linha em resultados/geracao_log.csv (acumulativo; nunca sobrescrito)

Uma suite ja existente NAO e gerada de novo (evita pagar duas vezes);
use --refazer para forcar.

Parametros (decisao de 16/11/2026):
  - Claude: claude-opus-5-5, effort "medium" explicito. Esse modelo nao aceita
    temperature; o raciocinio (thinking adaptativo) e sempre ligado.
  - DeepSeek: deepseek-chat, parametros padrao da API (sem temperature).
  - Nenhuma API oferece semente reprodutivel aqui: registrada como "n/d".
  - Sem fallback automatico de modelo: se o Claude recusar, a recusa e
    registrada e nenhuma suite e escrita, para que toda suite atribuida a um
    modelo tenha sido de fato gerada por ele.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
import re
from importlib.metadata import version
from pathlib import Path

from comum import RAIZ, RESULTADOS, SUITES, listar_exercicios

PROMPT = (RAIZ / "prompts" / "prompt_v1.txt").read_text()
BRUTAS = RAIZ / "respostas_brutas"
LOG = RESULTADOS / "geracao_log.csv"
MAX_TOKENS = 16000

MODELOS = {
    "claude": {"api": "anthropic", "modelo": "claude-opus-5-5",
               "parametros": {"max_tokens": MAX_TOKENS,
                              "output_config": {"effort": "medium"}}},
    "deepseek": {"api": "deepseek", "modelo": "deepseek-chat",
                 "parametros": {}},
}

CAMPOS_LOG = ["exercicio", "modelo", "execucao", "modelo_id_solicitado",
              "modelo_id_resposta", "parametros", "semente", "status",
              "motivo_parada", "tokens_entrada", "tokens_saida", "id_requisicao",
              "prompt_sha256", "sdk", "inicio", "fim", "erro"]


def carregar_env() -> None:
    """Le KEY=VALOR do .env na raiz do projeto (pai de tcc-piloto/) sem
    sobrescrever variaveis ja definidas. Nunca imprime valores."""
    for env in (RAIZ.parent / ".env", RAIZ / ".env"):
        if env.is_file():
            for linha in env.read_text().splitlines():
                linha = linha.strip()
                if linha and not linha.startswith("#") and "=" in linha:
                    chave, valor = linha.split("=", 1)
                    os.environ.setdefault(chave.strip(), valor.strip().strip('"').strip("'"))


def extrair_codigo(texto: str) -> str:
    """Pega o primeiro bloco ```python ... ``` da resposta."""
    m = re.search(r"```(?:python)?\s*(.*?)```", texto, re.S)
    return (m.group(1) if m else texto).strip()


def chamar_anthropic(cfg: dict, prompt: str) -> dict:
    import anthropic
    cli = anthropic.Anthropic()  # le ANTHROPIC_API_KEY do ambiente
    r = cli.messages.create(model=cfg["modelo"],
                            messages=[{"role": "user", "content": prompt}],
                            **cfg["parametros"])
    texto = "".join(b.text for b in r.content if b.type == "text")
    recusa = r.stop_reason == "refusal"
    return {"texto": texto, "bruto": r.to_dict(), "modelo_resposta": r.model,
            "motivo_parada": r.stop_reason,
            "status": "recusa" if recusa else ("truncada" if r.stop_reason == "max_tokens" else "ok"),
            "tokens_entrada": r.usage.input_tokens, "tokens_saida": r.usage.output_tokens,
            "id_requisicao": r._request_id, "sdk": f"anthropic {version('anthropic')}"}


def chamar_deepseek(cfg: dict, prompt: str) -> dict:
    from openai import OpenAI
    cli = OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url="https://api.deepseek.com")
    r = cli.chat.completions.create(model=cfg["modelo"],
                                    messages=[{"role": "user", "content": prompt}],
                                    **cfg["parametros"])
    escolha = r.choices[0]
    return {"texto": escolha.message.content or "", "bruto": r.model_dump(),
            "modelo_resposta": r.model, "motivo_parada": escolha.finish_reason,
            "status": "truncada" if escolha.finish_reason == "length" else "ok",
            "tokens_entrada": r.usage.prompt_tokens if r.usage else None,
            "tokens_saida": r.usage.completion_tokens if r.usage else None,
            "id_requisicao": r.id, "sdk": f"openai {version('openai')}"}


def registrar(linha: dict) -> None:
    RESULTADOS.mkdir(exist_ok=True)
    novo = not LOG.exists()
    with LOG.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS_LOG)
        if novo:
            w.writeheader()
        w.writerow(linha)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--execucoes", type=int, default=10,
                    help="repeticoes por modelo x exercicio (nao-determinismo)")
    ap.add_argument("--exercicio", action="append",
                    help="limita a estes exercicios (pode repetir)")
    ap.add_argument("--modelo", action="append", choices=list(MODELOS),
                    help="limita a estes modelos (pode repetir)")
    ap.add_argument("--simular", action="store_true",
                    help="so lista as chamadas que seriam feitas; nao chama API")
    ap.add_argument("--refazer", action="store_true",
                    help="gera de novo mesmo se a suite ja existir")
    args = ap.parse_args()

    exercicios = [e for e in listar_exercicios()
                  if not args.exercicio or e.name in args.exercicio]
    modelos = {k: v for k, v in MODELOS.items() if not args.modelo or k in args.modelo}

    pendentes = []
    for ex in exercicios:
        for apelido in modelos:
            for i in range(1, args.execucoes + 1):
                if args.refazer or not (SUITES / ex.name / apelido / f"run{i}.py").exists():
                    pendentes.append((ex, apelido, i))

    print(f"Chamadas de API a fazer: {len(pendentes)}")
    for apelido in modelos:
        n = sum(1 for _, a, _ in pendentes if a == apelido)
        print(f"  {apelido} ({MODELOS[apelido]['modelo']}): {n}")
    if args.simular or not pendentes:
        return

    carregar_env()
    for ex, apelido, i in pendentes:
        cfg = MODELOS[apelido]
        prompt = PROMPT.format(enunciado=(ex / "enunciado.md").read_text(),
                               referencia=(ex / "referencia.py").read_text())
        base = {"exercicio": ex.name, "modelo": apelido, "execucao": f"run{i}",
                "modelo_id_solicitado": cfg["modelo"],
                "parametros": json.dumps(cfg["parametros"], sort_keys=True),
                "semente": "n/d",
                "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                "inicio": dt.datetime.now().isoformat(timespec="seconds")}
        fn = chamar_anthropic if cfg["api"] == "anthropic" else chamar_deepseek
        try:
            r = fn(cfg, prompt)
        except Exception as e:  # erro de API/rede: registra e segue
            registrar({**base, "status": "erro", "fim": dt.datetime.now().isoformat(timespec="seconds"),
                       "erro": f"{type(e).__name__}: {str(e)[:300]}"})
            print(f"  {ex.name}/{apelido}/run{i}: ERRO {type(e).__name__}")
            continue

        bruta = BRUTAS / ex.name / apelido / f"run{i}.json"
        bruta.parent.mkdir(parents=True, exist_ok=True)
        bruta.write_text(json.dumps({"prompt": prompt, "parametros": cfg["parametros"],
                                     "modelo_id_solicitado": cfg["modelo"],
                                     "resposta": r["bruto"]}, ensure_ascii=False, indent=2,
                                    default=str))
        if r["status"] in ("ok", "truncada"):
            arq = SUITES / ex.name / apelido / f"run{i}.py"
            arq.parent.mkdir(parents=True, exist_ok=True)
            arq.write_text(extrair_codigo(r["texto"]) + "\n")
        registrar({**base, "modelo_id_resposta": r["modelo_resposta"], "status": r["status"],
                   "motivo_parada": r["motivo_parada"], "tokens_entrada": r["tokens_entrada"],
                   "tokens_saida": r["tokens_saida"], "id_requisicao": r["id_requisicao"],
                   "sdk": r["sdk"], "fim": dt.datetime.now().isoformat(timespec="seconds"),
                   "erro": ""})
        print(f"  {ex.name}/{apelido}/run{i}: {r['status']} ({r['motivo_parada']})")


if __name__ == "__main__":
    main()
