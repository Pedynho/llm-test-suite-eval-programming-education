"""Gera as suites do Claude pelo plano de assinatura (Claude Code, modo nao
interativo), em vez da API paga. Decisao do autor em 16/11/2026.

Uso:
    python 01a_gerar_claude_cli.py --execucoes 3 --simular
    python 01a_gerar_claude_cli.py --execucoes 3

Isolamento de cada execucao (uma sessao nova por execucao):
  - processo `claude -p` proprio, com diretorio de trabalho temporario VAZIO
    fora do projeto (nenhum CLAUDE.md, memoria ou arquivo do TCC e visivel);
  - --tools ""              nenhuma ferramenta (o modelo so responde texto);
  - --system-prompt         substitui o system prompt do Claude Code por uma
                            frase neutra (SYSTEM_PROMPT abaixo);
  - --setting-sources ""    ignora configuracoes de usuario/projeto/local
                            (hooks, plugins);
  - --strict-mcp-config     nenhum servidor MCP;
  - --no-session-persistence a sessao nao e gravada nem retomavel;
  - ANTHROPIC_API_KEY removida do ambiente, para usar o login do plano.
Modelo claude-opus-5-5, esforco medium (mesma decisao do script da API).
Temperatura e semente nao sao configuraveis por essa interface.

Saidas no mesmo layout de 01_gerar_suites.py.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
import subprocess
import tempfile
from pathlib import Path

from comum import RAIZ, SUITES, listar_exercicios

_spec = importlib.util.spec_from_file_location("gerar", Path(__file__).with_name("01_gerar_suites.py"))
gerar = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gerar)

MODELO = "claude-opus-5-5"
ESFORCO = "medium"
SYSTEM_PROMPT = "You are Claude, an AI assistant made by Anthropic."
APELIDO = "claude"
TIMEOUT = 900


def versao_cli() -> str:
    return subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()


def chamar(prompt: str) -> dict:
    comando = ["claude", "-p", "--model", MODELO, "--effort", ESFORCO,
               "--tools", "", "--system-prompt", SYSTEM_PROMPT,
               "--setting-sources", "", "--strict-mcp-config",
               "--no-session-persistence", "--output-format", "json"]
    ambiente = {k: v for k, v in os.environ.items()
                if k != "ANTHROPIC_API_KEY" and not k.startswith(("CLAUDECODE", "CLAUDE_CODE_"))}
    with tempfile.TemporaryDirectory(prefix="geracao_isolada_") as vazio:
        proc = subprocess.run(comando, input=prompt, cwd=vazio, env=ambiente,
                              capture_output=True, text=True, timeout=TIMEOUT)
    if proc.returncode != 0:
        raise RuntimeError(f"claude saiu com {proc.returncode}: {(proc.stderr or proc.stdout)[-300:]}")
    return {"comando": comando, "bruto": json.loads(proc.stdout)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--execucoes", type=int, default=10)
    ap.add_argument("--exercicio", action="append")
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--refazer", action="store_true")
    args = ap.parse_args()

    pendentes = [(ex, i) for ex in listar_exercicios()
                 if not args.exercicio or ex.name in args.exercicio
                 for i in range(1, args.execucoes + 1)
                 if args.refazer or not (SUITES / ex.name / APELIDO / f"run{i}.py").exists()]
    print(f"Execucoes do Claude pelo plano a fazer: {len(pendentes)}")
    if args.simular or not pendentes:
        return

    cli = versao_cli()
    for ex, i in pendentes:
        prompt = gerar.PROMPT.format(enunciado=(ex / "enunciado.md").read_text(),
                                     referencia=(ex / "referencia.py").read_text())
        base = {"exercicio": ex.name, "modelo": APELIDO, "execucao": f"run{i}",
                "modelo_id_solicitado": MODELO,
                "parametros": json.dumps({"interface": "claude-code -p (plano)", "effort": ESFORCO,
                                          "system_prompt": SYSTEM_PROMPT, "tools": "nenhuma"},
                                         sort_keys=True, ensure_ascii=False),
                "semente": "n/d", "sdk": cli,
                "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                "inicio": dt.datetime.now().isoformat(timespec="seconds")}
        try:
            r = chamar(prompt)
        except Exception as e:
            gerar.registrar({**base, "status": "erro", "erro": f"{type(e).__name__}: {str(e)[:300]}",
                             "fim": dt.datetime.now().isoformat(timespec="seconds")})
            print(f"  {ex.name}/{APELIDO}/run{i}: ERRO {e}")
            continue

        b = r["bruto"]
        modelos_usados = sorted((b.get("modelUsage") or {}).keys())
        bruta = gerar.BRUTAS / ex.name / APELIDO / f"run{i}.json"
        bruta.parent.mkdir(parents=True, exist_ok=True)
        bruta.write_text(json.dumps({"prompt": prompt, "comando": r["comando"], "resposta": b},
                                    ensure_ascii=False, indent=2))
        ok = not b.get("is_error") and modelos_usados == [MODELO]
        if ok:
            arq = SUITES / ex.name / APELIDO / f"run{i}.py"
            arq.parent.mkdir(parents=True, exist_ok=True)
            arq.write_text(gerar.extrair_codigo(b.get("result", "")) + "\n")
        uso = b.get("usage") or {}
        gerar.registrar({**base, "modelo_id_resposta": ";".join(modelos_usados),
                         "status": "ok" if ok else "erro", "motivo_parada": b.get("stop_reason") or b.get("subtype"),
                         "tokens_entrada": uso.get("input_tokens"), "tokens_saida": uso.get("output_tokens"),
                         "id_requisicao": b.get("session_id"),
                         "fim": dt.datetime.now().isoformat(timespec="seconds"),
                         "erro": "" if ok else f"is_error={b.get('is_error')} modelos={modelos_usados}"})
        print(f"  {ex.name}/{APELIDO}/run{i}: {'ok' if ok else 'ERRO'} (modelos: {modelos_usados})")


if __name__ == "__main__":
    main()
