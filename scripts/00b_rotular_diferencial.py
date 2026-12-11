"""Rotulo alternativo (abordagem b): teste diferencial contra a referencia.

O rotulo do Refactory (00_preparar_corpus.py, abordagem a) diz so que a
submissao passa nos 5 testes oficiais. Este script compara o valor devolvido
pela submissao com o da referencia em entradas geradas com semente fixa,
dentro do dominio definido em corpus/<ex>/dominio.py (escrito pelos
pesquisadores). Os dois rotulos coexistem; nenhum substitui o outro.

Seguranca: submissao e codigo nao confiavel. Cada uma roda num subprocesso
proprio (python -I), em diretorio temporario, com tempo-limite; nada dela e
importado neste processo. O dominio.py e confiavel e e importado.

Saidas:
  resultados/rotulos_diferencial.csv           linha por submissao
  resultados/entradas_diferencial/<ex>.json    entradas + saidas da referencia
"""
from __future__ import annotations

import ast
import csv
import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

from comum import RESULTADOS, executar, listar_exercicios

TEMPO_LIMITE = 60  # segundos por submissao, para todas as entradas juntas

EXECUTOR = '''
import ast, copy, importlib.util, json, sys
saida = open(sys.argv[3], "w")
try:
    spec = importlib.util.spec_from_file_location("alvo", "alvo.py")
    alvo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(alvo)
    funcao = getattr(alvo, sys.argv[2])
except BaseException as e:
    saida.write(json.dumps({"carga": type(e).__name__}) + "\\n"); sys.exit(0)
nova_lista = sys.argv[4] == "1"  # enunciado exige devolver lista nova sem alterar a recebida
for args in ast.literal_eval(open(sys.argv[1]).read()):  # repr preserva tuplas
    try:
        a = copy.deepcopy(args)
        valor = funcao(*a)
        r = {"ok": repr(valor)}
        if nova_lista and (valor is a[0] or a != args):
            r = {"ok": repr(valor) + " [altera ou devolve a lista recebida]"}
    except BaseException as e:
        r = {"erro": type(e).__name__}
    saida.write(json.dumps(r) + "\\n"); saida.flush()
'''


def carregar_dominio(ex: Path):
    spec = importlib.util.spec_from_file_location(f"dominio_{ex.name}", ex / "dominio.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def rodar(impl: Path, funcao: str, entradas: list,
          nova_lista: bool = False) -> tuple[list[dict], bool]:
    """Roda impl em todas as entradas, isolado. Devolve (resultados, estourou)."""
    d = Path(tempfile.mkdtemp(prefix="dif_"))
    try:
        shutil.copy(impl, d / "alvo.py")
        (d / "executor.py").write_text(EXECUTOR)
        (d / "entradas.txt").write_text(repr(entradas))
        codigo, _ = executar([sys.executable, "-I", "executor.py", "entradas.txt", funcao,
                              "resultado.jsonl", "1" if nova_lista else "0"], d, TEMPO_LIMITE)
        arq = d / "resultado.jsonl"
        linhas = arq.read_text().splitlines() if arq.exists() else []
        return [json.loads(l) for l in linhas if l.strip()], codigo is None
    finally:
        shutil.rmtree(d, ignore_errors=True)


def usa_sort_sorted(fonte: str) -> bool | None:
    """Chama sorted(...) ou .sort(...)? So analise estatica (ast.parse nao executa)."""
    try:
        arvore = ast.parse(fonte)
    except SyntaxError:
        return None
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call):
            f = no.func
            if (isinstance(f, ast.Name) and f.id == "sorted") or \
               (isinstance(f, ast.Attribute) and f.attr in ("sort", "sorted")):
                return True
    return False


def main():
    destino_entradas = RESULTADOS / "entradas_diferencial"
    destino_entradas.mkdir(parents=True, exist_ok=True)
    rot_a = {}
    with (RESULTADOS / "rotulos.csv").open() as f:
        rot_a = {(r["exercicio"], r["submissao"]): r["rotulo"] for r in csv.DictReader(f)}

    linhas = []
    for ex in listar_exercicios():
        if not (ex / "dominio.py").exists():
            print(f"  {ex.name}: sem dominio.py, pulado")
            continue
        dom = carregar_dominio(ex)
        casos = dom.gerar_entradas()
        categorias = [c for c, _ in casos]
        entradas = [a for _, a in casos]
        nova_lista = getattr(dom, "EXIGE_NOVA_LISTA", False)
        esperado, estourou = rodar(ex / "referencia.py", dom.FUNCAO, entradas, nova_lista)
        if estourou or len(esperado) != len(entradas) or any("ok" not in r for r in esperado):
            sys.exit(f"{ex.name}: a referencia falhou em alguma entrada; corrija o dominio.")
        (destino_entradas / f"{ex.name}.json").write_text(json.dumps(
            {"funcao": dom.FUNCAO, "semente": dom.SEMENTE,
             "casos": [{"categoria": c, "args": repr(a), "esperado": r["ok"]}
                       for c, a, r in zip(categorias, entradas, esperado)]}, indent=1))

        for sub in sorted((ex / "submissoes").glob("*.py")):
            obtido, estourou = rodar(sub, dom.FUNCAO, entradas, nova_lista)
            carga = obtido[0].get("carga") if obtido and "carga" in obtido[0] else ""
            falhas = [c for c, e, o in zip(categorias, esperado, obtido) if o.get("ok") != e["ok"]]
            nao_rodadas = 0 if carga else len(entradas) - len(obtido)
            correta = not carga and not estourou and not falhas and nao_rodadas == 0
            cats = sorted(set(falhas) | ({"tempo_esgotado"} if estourou else set()))
            linhas.append({
                "exercicio": ex.name, "submissao": sub.stem,
                "rotulo_diferencial": "correta" if correta else "incorreta",
                "rotulo_refactory": rot_a.get((ex.name, sub.stem), ""),
                "entradas": len(entradas), "entradas_divergentes": len(falhas),
                "entradas_nao_executadas": nao_rodadas, "estourou_tempo": estourou,
                "erro_carga": carga, "categorias_divergentes": ";".join(cats),
                "usa_sort_sorted": usa_sort_sorted(sub.read_text(errors="replace")),
            })
            l = linhas[-1]
            print(f"  {ex.name}/{sub.stem}: {l['rotulo_diferencial']} (refactory: {l['rotulo_refactory']})"
                  + (f" [{l['categorias_divergentes']}]" if cats else ""))

    with (RESULTADOS / "rotulos_diferencial.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)

    # sanidade: as entradas oficiais estao incluidas, logo toda incorreta (a)
    # tem de ser incorreta (b)
    viol = [l["submissao"] for l in linhas
            if l["rotulo_refactory"] == "incorreta" and l["rotulo_diferencial"] == "correta"]
    print(f"\nGravado em {RESULTADOS}/rotulos_diferencial.csv"
          f"\nincorreta(a) mas correta(b) [deveria ser vazio]: {viol}")


if __name__ == "__main__":
    main()
