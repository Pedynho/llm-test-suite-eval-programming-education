# Resultados do piloto

Suites geradas: 6  |  validas (entram nas correlacoes): 6  |  exercicios: 1

## Por suite

| modelo   | execucao   | passa_na_referencia   |   n_testes |   cobertura_linha |   cobertura_ramo |   mutation_score |   taxa_deteccao |   taxa_falso_alarme |
|:---------|:-----------|:----------------------|-----------:|------------------:|-----------------:|-----------------:|----------------:|--------------------:|
| claude   | run1       | True                  |          8 |               100 |              100 |             75   |            87.5 |                   0 |
| claude   | run2       | True                  |          6 |               100 |              100 |             75   |            75   |                   0 |
| claude   | run3       | True                  |          5 |               100 |              100 |             87.5 |            37.5 |                   0 |
| deepseek | run1       | True                  |          4 |               100 |              100 |             75   |            62.5 |                   0 |
| deepseek | run2       | True                  |          3 |               100 |              100 |             87.5 |            50   |                   0 |
| deepseek | run3       | True                  |          7 |               100 |              100 |             87.5 |            75   |                   0 |

## Correlacoes (Spearman, so suites validas)

| relacao | rho | p |
|---|---|---|
| mutation score x deteccao real | -0.594 | 0.214 |
| cobertura de ramo x deteccao real | constante | - |
| tamanho da suite x deteccao real | +0.812 | 0.050 |
| tamanho da suite x mutation score | -0.293 | 0.573 |

## Correlacao parcial

mutation score x deteccao real, controlando 1 variavel(is) (tamanho da suite / cobertura): rho = -0.638 (p = 0.247)
