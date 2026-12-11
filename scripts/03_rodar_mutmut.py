"""QP2: forca da suite contra defeitos ARTIFICIAIS (mutantes).
Saida: resultados/mutacao.csv
"""
import csv
from comum import RESULTADOS, listar_exercicios, listar_suites, montar_workdir, rodar_mutmut

def main():
    RESULTADOS.mkdir(exist_ok=True)
    linhas = []
    for ex in listar_exercicios():
        ref = ex / "referencia.py"
        for modelo, execucao, suite in listar_suites(ex.name):
            wd = montar_workdir(ref, [suite])
            m = rodar_mutmut(wd)
            linhas.append({"exercicio": ex.name, "modelo": modelo,
                           "execucao": execucao, **m})
            if m["mutation_score"] is None:
                print(f"  {modelo}/{execucao}: mutmut sem resultado (tempo esgotado ou 0 mutantes)")
            else:
                print(f"  {modelo}/{execucao}: {m['mutantes_total'] - m['mutantes_sobreviventes']}"
                      f"/{m['mutantes_total']} mortos -> score {m['mutation_score']:.1f}%")

    destino = RESULTADOS / "mutacao.csv"
    with destino.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)
    print(f"\nGravado em {destino}")

if __name__ == "__main__":
    main()
