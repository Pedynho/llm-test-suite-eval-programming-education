"""Dominio de entradas do oraculo diferencial (abordagem b) para sort_age.

Arquivo ESCRITO PELOS PESQUISADORES (confiavel), nao pelo aluno nem pelo LLM.
Cada entrada e (categoria, [lst]). A submissao e considerada correta se, em
TODAS as entradas, devolve o mesmo valor que a referencia (comparacao por
repr: a lista deve conter as mesmas tuplas, da mais velha para a mais nova).

Decisoes de dominio (revisar com o orientador):
  - lst: lista de tuplas (genero, idade), genero "M" ou "F", tamanho 0 a 15
    (lista vazia DENTRO: esta nos testes oficiais).
  - Idades inteiras DISTINTAS ("no two members ... are of the same age"),
    em [0, 120]. Idades repetidas ficam FORA.
  - Modificar a lista de entrada nao e verificado (a referencia ordena a
    propria lista); so o valor devolvido e comparado.
"""
import random

FUNCAO = "sort_age"
SEMENTE = 20261116
N_ALEATORIAS = 300

OFICIAIS = [  # os casos ans/ do Refactory
    [[("F", 19)]],
    [[("M", 35), ("F", 18), ("M", 23), ("F", 19), ("M", 30), ("M", 17)]],
    [[("F", 18), ("M", 23), ("F", 19), ("M", 30), ("M", 17)]],
    [[("F", 18), ("M", 23), ("F", 19), ("M", 30)]],
    [[("M", 23), ("F", 19), ("M", 30)]],
    [[]],
]


def _pessoas(rng, idades):
    return [(rng.choice("MF"), i) for i in idades]


def _idades(rng, n_min=0, n_max=15):
    return rng.sample(range(0, 121), rng.randint(n_min, n_max))


def gerar_entradas():
    rng = random.Random(SEMENTE)
    e = [("oficial", x) for x in OFICIAIS]
    especiais = {
        "vazia": lambda: [[]],
        "um_elemento": lambda: [_pessoas(rng, _idades(rng, 1, 1))],
        "dois_elementos": lambda: [_pessoas(rng, _idades(rng, 2, 2))],
        "ja_decrescente": lambda: [_pessoas(rng, sorted(_idades(rng, 2), reverse=True))],
        "crescente": lambda: [_pessoas(rng, sorted(_idades(rng, 2)))],
        "mesmo_genero": lambda: [[(g, i) for g in [rng.choice("MF")] for i in _idades(rng, 2)]],
        "idades_extremas": lambda: [_pessoas(rng, rng.sample([0, 1, 2, 118, 119, 120] +
                                                             list(range(30, 40)), rng.randint(2, 8)))],
    }
    for cat, f in especiais.items():
        e += [(cat, f()) for _ in range(20)]
    for _ in range(N_ALEATORIAS):
        e.append(("aleatoria", [_pessoas(rng, _idades(rng))]))
    return e
