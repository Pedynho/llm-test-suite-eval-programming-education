"""QP1: a suite gerada roda? quantos testes/assercoes tem? que cobertura atinge?

Tamanho da suite e registrado aqui porque e variavel de CONTROLE na analise
(Papadakis et al., ICSE 2018).
Saida: resultados/validade.csv
"""
import csv
from comum import (CORPUS, RESULTADOS, listar_exercicios, listar_suites,
                   metricas_estaticas, montar_workdir, rodar_cobertura, rodar_pytest)


def _pct(v):
    return "n/d" if v is None else f"{v:.0f}%"


def main():
    RESULTADOS.mkdir(exist_ok=True)
    linhas = []
    for ex in listar_exercicios():
        ref = ex / "referencia.py"
        for modelo, execucao, suite in listar_suites(ex.name):
            wd = montar_workdir(ref, [suite])
            r = rodar_pytest(wd)
            cov = rodar_cobertura(wd)
            est = metricas_estaticas(suite)
            linhas.append({
                "exercicio": ex.name, "modelo": modelo, "execucao": execucao,
                "executavel": r["executavel"],
                "passa_na_referencia": r["codigo_saida"] == 0,
                **est, **cov,
            })
            print(f"  {modelo}/{execucao}: exec={r['executavel']} "
                  f"passa_ref={r['codigo_saida'] == 0} testes={est['n_testes']} "
                  f"cob_linha={_pct(cov['cobertura_linha'])} cob_ramo={_pct(cov['cobertura_ramo'])}")

    destino = RESULTADOS / "validade.csv"
    with destino.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)
    print(f"\nGravado em {destino}")

if __name__ == "__main__":
    main()
