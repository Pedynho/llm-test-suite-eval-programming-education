"""Dominio de entradas do oraculo diferencial (abordagem b) para top_k.

Arquivo ESCRITO PELOS PESQUISADORES (confiavel), nao pelo aluno nem pelo LLM.
Cada entrada e (categoria, [lst, k]). A submissao e considerada correta se,
em TODAS as entradas, devolve o mesmo valor que a referencia (comparacao por
repr: lista e tupla sao diferentes).

Decisoes de dominio (derivadas do enunciado e da referencia; revisar com o
orientador):
  - lst: lista de inteiros ("accepts a list of integers"), com negativos,
    zero e repetidos; tamanho de 1 a 15. Lista vazia fica FORA (o enunciado
    nao a menciona e os testes oficiais nao a usam).
  - k: 0 <= k <= len(lst). k = 0 e k = len(lst) estao nos testes oficiais;
    k > len(lst) fica FORA (a propria referencia levanta ValueError).
  - Valores em [-1000, 1000]: o oraculo e comportamental; desempenho so conta
    se a submissao estourar o tempo-limite do rotulador.
  - Modificar a lista de entrada e permitido (a referencia modifica); cada
    chamada recebe uma copia, e so o valor devolvido e comparado.
  - A regra "nao usar sort/sorted" NAO entra no rotulo: e verificada a parte
    (coluna usa_sort_sorted), porque o oraculo diferencial so ve comportamento.
"""
import random

FUNCAO = "top_k"
SEMENTE = 20261116
N_ALEATORIAS = 300

OFICIAIS = [  # os 5 casos ans/ do Refactory
    [[9, 9, 4, 9, 7, 9, 3, 1, 6], 5],
    [[9, 8, 4, 5, 7, 2, 3, 1, 6], 5],
    [[4, 5, 2, 3, 1, 6], 6],
    [[4, 5, 2, 3, 1, 6], 3],
    [[4, 5, 2, 3, 1, 6], 0],
]


def _lista(rng, lo, hi, n_min=1, n_max=15):
    return [rng.randint(lo, hi) for _ in range(rng.randint(n_min, n_max))]


def gerar_entradas():
    rng = random.Random(SEMENTE)
    e = [("oficial", x) for x in OFICIAIS]
    especiais = {
        "k_zero": lambda: (lambda l: [l, 0])(_lista(rng, -1000, 1000)),
        "k_um": lambda: (lambda l: [l, 1])(_lista(rng, -1000, 1000)),
        "k_tamanho": lambda: (lambda l: [l, len(l)])(_lista(rng, -1000, 1000)),
        "so_negativos": lambda: (lambda l: [l, rng.randint(0, len(l))])(_lista(rng, -1000, -1)),
        "repetidos": lambda: (lambda l: [l, rng.randint(0, len(l))])(_lista(rng, -3, 3, 4, 15)),
        "todos_iguais": lambda: (lambda v, n: [[v] * n, rng.randint(0, n)])(
            rng.randint(-1000, 1000), rng.randint(1, 15)),
        "um_elemento": lambda: [[rng.randint(-1000, 1000)], rng.randint(0, 1)],
    }
    for cat, f in especiais.items():
        e += [(cat, f()) for _ in range(20)]
    for _ in range(N_ALEATORIAS):
        l = _lista(rng, -1000, 1000)
        e.append(("aleatoria", [l, rng.randint(0, len(l))]))
    return e
