"""Quantos mutantes o mutmut gera para a solucao de referencia de cada exercicio?

Usa os testes oficiais do exercicio como suite (codigo confiavel, sem LLM).
Serve para antecipar o efeito de teto do mutation score antes de gerar as
suites: com poucos mutantes, qualquer suite razoavel mata todos.
Saida: resultados/mutantes_referencia.csv
"""
import csv
from comum import RESULTADOS, listar_exercicios, montar_workdir, rodar_mutmut


def main():
    RESULTADOS.mkdir(exist_ok=True)
    linhas = []
    for ex in listar_exercicios():
        wd = montar_workdir(ex / "referencia.py", [ex / "testes_oficiais.py"])
        m = rodar_mutmut(wd)
        linhas.append({"exercicio": ex.name, **m})
        print(f"  {ex.name}: {m['mutantes_total']} mutantes, "
              f"{m['mutantes_sobreviventes']} sobrevivem aos testes oficiais")

    destino = RESULTADOS / "mutantes_referencia.csv"
    with destino.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)
    print(f"\nGravado em {destino}")


if __name__ == "__main__":
    main()
