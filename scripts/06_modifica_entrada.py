"""Analise qualitativa (QP4): quais submissoes alteram a lista recebida?

Muitos falsos alarmes vem de testes que supoem que a entrada nao e
modificada. Este script executa cada submissao (codigo nao confiavel: em
subprocesso, diretorio temporario e com tempo-limite) sobre uma entrada de
exemplo e registra se a lista recebida mudou.
Saida: resultados/modifica_entrada.csv
"""
import csv, shutil, sys, tempfile
from pathlib import Path
from comum import RESULTADOS, listar_exercicios, executar

ENTRADAS = {  # uma entrada de exemplo por exercicio (args posicionais)
    "search_refactory": "(5, [1, 3, 5, 7])",
    "remove_extras_refactory": "([5, 2, 1, 2, 3],)",
    "sort_age_refactory": "([('M', 23), ('F', 19), ('M', 30)],)",
    "top_k_refactory": "([9, 9, 4, 9, 7, 9, 3, 9, 1, 9], 3)",
}
FUNCAO = {"search_refactory": "search", "remove_extras_refactory": "remove_extras",
          "sort_age_refactory": "sort_age", "top_k_refactory": "top_k"}

EXECUTOR = """import ast, copy, importlib.util, sys
args = ast.literal_eval(sys.argv[1]); antes = copy.deepcopy(args)
spec = importlib.util.spec_from_file_location("alvo", "alvo.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
getattr(m, sys.argv[2])(*args)
print("MODIFICOU" if args != antes else "INTACTA")
"""


def main():
    linhas = []
    for ex in listar_exercicios():
        for sub in sorted((ex / "submissoes").glob("*.py")):
            d = Path(tempfile.mkdtemp(prefix="oag_"))
            try:
                shutil.copy(sub, d / "alvo.py")
                (d / "executor.py").write_text(EXECUTOR)
                codigo, saida = executar([sys.executable, "executor.py", ENTRADAS[ex.name],
                                          FUNCAO[ex.name]], d, 10)
            finally:
                shutil.rmtree(d, ignore_errors=True)
            estado = ("modificou" if "MODIFICOU" in saida else
                      "intacta" if "INTACTA" in saida else "erro")
            linhas.append({"exercicio": ex.name, "submissao": sub.stem, "entrada": estado})
    destino = RESULTADOS / "modifica_entrada.csv"
    with destino.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)
    print(f"Gravado em {destino}")


if __name__ == "__main__":
    main()
