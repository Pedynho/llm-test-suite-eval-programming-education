"""QP3 e QP4: a suite reprova as submissoes ERRADAS? reprova alguma CERTA?
Saida: resultados/deteccao.csv  (linha por suite)
       resultados/deteccao_detalhe.csv (linha por suite x submissao)
"""
import csv, shutil
from concurrent.futures import ThreadPoolExecutor
from comum import RESULTADOS, listar_exercicios, listar_suites, montar_workdir, rodar_pytest

# Tempo-limite por par (submissao, suite). 10 s cobre com folga uma suite
# normal; o excedente e laco infinito ou algoritmo inviavel e conta como
# reprovacao. (Ate 30/11/2026 era 120 s; ver docs/estado-tcc.md.)
TEMPO_LIMITE = 10
# Pares rodados em paralelo (cada um em subprocesso e diretorio proprios).
# Nao altera os resultados; so o tempo total. (Ate 30/11/2026 era sequencial.)
PARALELO = 6

def rodar_par(sub, suite):
    wd = montar_workdir(sub, [suite])
    try:
        return rodar_pytest(wd, timeout=TEMPO_LIMITE)
    finally:
        shutil.rmtree(wd, ignore_errors=True)

def carregar_rotulos():
    with (RESULTADOS / "rotulos.csv").open() as f:
        return {(r["exercicio"], r["submissao"]): r["rotulo"] for r in csv.DictReader(f)}

def main():
    rotulos = carregar_rotulos()
    resumo, detalhe = [], []
    for ex in listar_exercicios():
        subs = sorted((ex / "submissoes").glob("*.py"))
        for modelo, execucao, suite in listar_suites(ex.name):
            inc_total = inc_pegas = cor_total = cor_reprovadas = n_tempo = 0
            with ThreadPoolExecutor(PARALELO) as pool:
                resultados = list(pool.map(lambda s: rodar_par(s, suite), subs))
            for sub, r in zip(subs, resultados):
                rotulo = rotulos[(ex.name, sub.stem)]
                reprovou = r["codigo_saida"] != 0   # tempo esgotado conta como reprovacao
                n_tempo += r["estourou_tempo"]
                detalhe.append({"exercicio": ex.name, "modelo": modelo,
                                "execucao": execucao, "submissao": sub.stem,
                                "rotulo": rotulo, "suite_reprovou": reprovou,
                                "estourou_tempo": r["estourou_tempo"]})
                if rotulo == "incorreta":
                    inc_total += 1; inc_pegas += reprovou
                else:
                    cor_total += 1; cor_reprovadas += reprovou

            taxa_det = 100.0 * inc_pegas / inc_total if inc_total else None
            taxa_fa = 100.0 * cor_reprovadas / cor_total if cor_total else None
            resumo.append({"exercicio": ex.name, "modelo": modelo, "execucao": execucao,
                           "incorretas": inc_total, "incorretas_detectadas": inc_pegas,
                           "taxa_deteccao": taxa_det,
                           "corretas": cor_total, "corretas_reprovadas": cor_reprovadas,
                           "taxa_falso_alarme": taxa_fa,
                           "execucoes_tempo_esgotado": n_tempo})
            print(f"  {modelo}/{execucao}: detectou {inc_pegas}/{inc_total} erradas "
                  f"({'n/d' if taxa_det is None else f'{taxa_det:.1f}%'}) | "
                  f"falso alarme {cor_reprovadas}/{cor_total} | tempo esgotado {n_tempo}")

    for nome, linhas in [("deteccao.csv", resumo), ("deteccao_detalhe.csv", detalhe)]:
        with (RESULTADOS / nome).open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(linhas[0]))
            w.writeheader(); w.writerows(linhas)
    print(f"\nGravado em {RESULTADOS}/deteccao.csv e deteccao_detalhe.csv")

if __name__ == "__main__":
    main()
