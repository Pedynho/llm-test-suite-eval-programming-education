"""Rotula cada submissao como correta/incorreta usando a suite oficial do docente.

Esse rotulo e o ground truth do estudo. Nenhum LLM participa desta etapa.
Saida: resultados/rotulos.csv
"""
import csv
from comum import CORPUS, RESULTADOS, listar_exercicios, montar_workdir, rodar_pytest

def main():
    RESULTADOS.mkdir(exist_ok=True)
    linhas = []
    for ex in listar_exercicios():
        oficial = ex / "testes_oficiais.py"
        for sub in sorted((ex / "submissoes").glob("*.py")):
            wd = montar_workdir(sub, [oficial])
            r = rodar_pytest(wd)
            correta = r["codigo_saida"] == 0
            linhas.append({
                "exercicio": ex.name, "submissao": sub.stem,
                "rotulo": "correta" if correta else "incorreta",
                "testes_oficiais_falhos": r["falharam"] + r["erros"],
                "estourou_tempo": r["estourou_tempo"],
            })
            print(f"  {ex.name}/{sub.stem}: {'CORRETA' if correta else 'incorreta'}")

    destino = RESULTADOS / "rotulos.csv"
    with destino.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)
    n_inc = sum(1 for l in linhas if l["rotulo"] == "incorreta")
    print(f"\n{len(linhas)} submissoes -> {n_inc} incorretas. Gravado em {destino}")

if __name__ == "__main__":
    main()
