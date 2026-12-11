"""QP5: mutation score prediz deteccao de defeito real de estudante?

Calcula correlacao de Spearman BRUTA e PARCIAL (controlando tamanho da suite e
cobertura), porque Papadakis et al. (ICSE 2018) mostraram que correlacoes entre
mutation score e deteccao de falha real ficam fracas ao controlar o tamanho.

Se existir resultados/rotulos_diferencial.csv (00b_rotular_diferencial.py),
calcula tambem deteccao e falso alarme com o rotulo diferencial (abordagem b),
a partir de deteccao_detalhe.csv, ao lado dos do rotulo do Refactory (a).

Saida: resultados/analise.csv e resultados/resumo.md
"""
import numpy as np
import pandas as pd
from scipy import stats

from comum import RESULTADOS


def spearman_parcial(x, y, controles):
    """rho de Spearman entre x e y removendo o efeito linear dos controles
    (tudo em ranks). Controles sem variancia sao descartados."""
    rx, ry = stats.rankdata(x), stats.rankdata(y)
    cols = [stats.rankdata(c) for c in controles if np.std(c) > 0]
    if not cols:
        r, p = stats.spearmanr(x, y)
        return r, p, 0
    Z = np.column_stack([np.ones(len(rx))] + cols)
    res_x = rx - Z @ np.linalg.lstsq(Z, rx, rcond=None)[0]
    res_y = ry - Z @ np.linalg.lstsq(Z, ry, rcond=None)[0]
    r = stats.pearsonr(res_x, res_y)[0]
    # O pearsonr usa gl = n - 2, que ignora os controles. Na correlacao
    # parcial com k variaveis de controle, gl = n - 2 - k (teste bilateral).
    k = Z.shape[1] - 1
    gl = len(rx) - 2 - k
    t = r * np.sqrt(gl / (1 - r ** 2))
    p = 2 * stats.t.sf(abs(t), gl)
    return r, p, k


def metricas_diferencial(det_detalhe: pd.DataFrame, rot_b: pd.DataFrame) -> pd.DataFrame:
    """Deteccao e falso alarme por suite usando o rotulo diferencial (b)."""
    d = det_detalhe.merge(rot_b[["exercicio", "submissao", "rotulo_diferencial"]],
                          on=["exercicio", "submissao"], how="inner")
    saida = []
    for (ex, mo, ru), g in d.groupby(["exercicio", "modelo", "execucao"]):
        inc = g[g.rotulo_diferencial == "incorreta"]
        cor = g[g.rotulo_diferencial == "correta"]
        saida.append({"exercicio": ex, "modelo": mo, "execucao": ru,
                      "incorretas_dif": len(inc), "corretas_dif": len(cor),
                      "taxa_deteccao_dif": 100.0 * inc.suite_reprovou.sum() / len(inc) if len(inc) else None,
                      "taxa_falso_alarme_dif": 100.0 * cor.suite_reprovou.sum() / len(cor) if len(cor) else None})
    return pd.DataFrame(saida)


def tabela_correlacoes(df, pares):
    tabela = []
    for a, b, rotulo in pares:
        if df[a].std() == 0 or df[b].std() == 0:
            tabela.append(f"| {rotulo} | constante | - |")
            continue
        r, p = stats.spearmanr(df[a], df[b])
        tabela.append(f"| {rotulo} | {r:+.3f} | {p:.3f} |")
    return ["| relacao | rho | p |", "|---|---|---|"] + tabela


def main():
    val = pd.read_csv(RESULTADOS / "validade.csv")
    mut = pd.read_csv(RESULTADOS / "mutacao.csv")
    det = pd.read_csv(RESULTADOS / "deteccao.csv")

    chave = ["exercicio", "modelo", "execucao"]
    todas = val.merge(mut, on=chave).merge(det, on=chave)
    arq_b = RESULTADOS / "rotulos_diferencial.csv"
    tem_b = arq_b.exists()
    if tem_b:
        rot_b = pd.read_csv(arq_b)
        todas = todas.merge(metricas_diferencial(pd.read_csv(RESULTADOS / "deteccao_detalhe.csv"),
                                                 rot_b), on=chave, how="left")
    todas.to_csv(RESULTADOS / "analise.csv", index=False)
    # QP2-QP5 so com suites validas (executam e passam na referencia): numa
    # suite que ja falha no codigo original, todo mutante "morre" e o MS nao
    # tem significado.
    df = todas[todas["executavel"] & todas["passa_na_referencia"]]

    linhas = ["# Resultados do piloto\n",
              f"Suites geradas: {len(todas)}  |  validas (entram nas correlacoes): {len(df)}"
              f"  |  exercicios: {todas.exercicio.nunique()}\n",
              "## Por suite\n",
              todas[["modelo", "execucao", "passa_na_referencia", "n_testes", "cobertura_linha",
                     "cobertura_ramo", "mutation_score", "taxa_deteccao", "taxa_falso_alarme"]]
              .to_markdown(index=False), "\n## Correlacoes (Spearman, so suites validas)\n"]

    pares = [("mutation_score", "taxa_deteccao", "mutation score x deteccao real"),
             ("cobertura_ramo", "taxa_deteccao", "cobertura de ramo x deteccao real"),
             ("n_testes", "taxa_deteccao", "tamanho da suite x deteccao real"),
             ("n_testes", "mutation_score", "tamanho da suite x mutation score")]

    linhas += tabela_correlacoes(df, pares)

    linhas.append("\n## Correlacao parcial\n")
    if df["mutation_score"].std() == 0 or df["taxa_deteccao"].std() == 0:
        linhas.append("mutation score x deteccao real: indefinida "
                      "(uma das variaveis e constante entre as suites validas)\n")
    else:
        r, p, k = spearman_parcial(df["mutation_score"], df["taxa_deteccao"],
                                   [df["n_testes"].values, df["cobertura_ramo"].values])
        linhas.append(f"mutation score x deteccao real, controlando {k} variavel(is) "
                      f"(tamanho da suite / cobertura): rho = {r:+.3f} (p = {p:.3f})\n")

    if tem_b:
        linhas += ["\n## Rotulo diferencial (abordagem b)\n",
                   f"Rotulos: {(rot_b.rotulo_diferencial == 'correta').sum()} corretas, "
                   f"{(rot_b.rotulo_diferencial == 'incorreta').sum()} incorretas "
                   f"(Refactory: {(rot_b.rotulo_refactory == 'correta').sum()} / "
                   f"{(rot_b.rotulo_refactory == 'incorreta').sum()}). "
                   f"Divergem do Refactory: {(rot_b.rotulo_diferencial != rot_b.rotulo_refactory).sum()}.\n",
                   todas[["modelo", "execucao", "passa_na_referencia", "taxa_deteccao", "taxa_deteccao_dif",
                          "taxa_falso_alarme", "taxa_falso_alarme_dif"]].to_markdown(index=False),
                   "\n### Correlacoes com o rotulo diferencial (Spearman, so suites validas)\n"]
        linhas += tabela_correlacoes(df, [
            ("mutation_score", "taxa_deteccao_dif", "mutation score x deteccao real (b)"),
            ("cobertura_ramo", "taxa_deteccao_dif", "cobertura de ramo x deteccao real (b)"),
            ("n_testes", "taxa_deteccao_dif", "tamanho da suite x deteccao real (b)"),
            ("mutation_score", "taxa_falso_alarme_dif", "mutation score x falso alarme (b)")])

        # QP5 como descrita na metodologia (Sec. 4): rotulo diferencial,
        # controle so pelo numero de testes, conjunto e cada modelo.
        linhas.append("\n## QP5 (metodologia): conjunto e por modelo, rotulo diferencial\n")
        linhas += ["| grupo | n | rho(MS,TD) | p | rho(n,TD) | p | parcial MS,TD.n | p |",
                   "|---|---|---|---|---|---|---|---|"]
        grupos = [("todas", df)] + [(m, g) for m, g in df.groupby("modelo")]
        for nome, g in grupos:
            cel = []
            for a in ["mutation_score", "n_testes"]:
                if g[a].std() == 0 or g["taxa_deteccao_dif"].std() == 0:
                    cel += ["constante", "-"]
                else:
                    r, p = stats.spearmanr(g[a], g["taxa_deteccao_dif"])
                    cel += [f"{r:+.3f}", f"{p:.3f}"]
            if g["mutation_score"].std() == 0 or g["taxa_deteccao_dif"].std() == 0:
                cel += ["indefinida", "-"]
            else:
                r, p, _ = spearman_parcial(g["mutation_score"], g["taxa_deteccao_dif"],
                                           [g["n_testes"].values])
                cel += [f"{r:+.3f}", f"{p:.3f}"]
            linhas.append(f"| {nome} | {len(g)} | " + " | ".join(cel) + " |")

        linhas.append("\n## Descritivo por exercicio e modelo (rotulo diferencial, suites validas)\n")
        desc = (df.groupby(["exercicio", "modelo"])
                  .agg(suites=("execucao", "count"),
                       ms_min=("mutation_score", "min"), ms_max=("mutation_score", "max"),
                       td_min=("taxa_deteccao_dif", "min"), td_med=("taxa_deteccao_dif", "median"),
                       td_max=("taxa_deteccao_dif", "max"),
                       tfa_min=("taxa_falso_alarme_dif", "min"), tfa_med=("taxa_falso_alarme_dif", "median"),
                       tfa_max=("taxa_falso_alarme_dif", "max"))
                  .round(1).reset_index())
        linhas.append(desc.to_markdown(index=False))

    texto = "\n".join(linhas)
    (RESULTADOS / "resumo.md").write_text(texto)
    print(texto)


if __name__ == "__main__":
    main()
