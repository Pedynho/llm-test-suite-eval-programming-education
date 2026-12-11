"""Dominio de entradas do oraculo diferencial (abordagem b) para search.

Arquivo ESCRITO PELOS PESQUISADORES (confiavel), nao pelo aluno nem pelo LLM.
Cada entrada e (categoria, [x, seq]). A submissao e considerada correta se,
em TODAS as entradas, devolve o mesmo valor que a referencia (comparacao por
repr).

O enunciado do Refactory (question_1) traz so o titulo "Sequential Search";
a especificacao vem da referencia e dos testes oficiais: devolver a posicao
em que x seria inserido na sequencia ordenada seq.

Decisoes de dominio (revisar com o orientador):
  - seq: lista OU tupla (os testes oficiais usam as duas) de inteiros
    DISTINTOS em ordem crescente, tamanho 0 a 15. Sequencia nao ordenada
    fica FORA (a busca pressupoe ordem). Repetidos ficam FORA (os testes
    oficiais nao os usam e a posicao de insercao com empates nao e
    especificada).
  - x: inteiro; pode estar ou nao em seq, ser menor que todos ou maior que
    todos. Valores em [-1000, 1000].
"""
import random

FUNCAO = "search"
SEMENTE = 20261116
N_ALEATORIAS = 300

OFICIAIS = [  # os 11 casos ans/ do Refactory
    [42, (-5, 1, 3, 5, 7, 10)], [42, [1, 5, 10]], [5, (1, 5, 10)],
    [7, [1, 5, 10]], [3, (1, 5, 10)], [-5, (1, 5, 10)],
    [10, (-5, -1, 3, 5, 7, 10)], [-100, (-5, -1, 3, 5, 7, 10)],
    [0, (-5, -1, 3, 5, 7, 10)], [100, []], [-100, ()],
]


def _seq(rng, n_min=0, n_max=15):
    n = rng.randint(n_min, n_max)
    valores = sorted(rng.sample(range(-1000, 1001), n))
    return tuple(valores) if rng.random() < 0.5 else valores


def gerar_entradas():
    rng = random.Random(SEMENTE)
    e = [("oficial", x) for x in OFICIAIS]

    def presente():
        s = _seq(rng, 1); return [rng.choice(list(s)), s]

    def ausente_meio():
        s = _seq(rng, 2)
        livres = [v for v in range(s[0], s[-1]) if v not in s]
        return [rng.choice(livres) if livres else s[0] - 1, s]

    especiais = {
        "vazia": lambda: [rng.randint(-1000, 1000), [] if rng.random() < 0.5 else ()],
        "menor_que_todos": lambda: (lambda s: [s[0] - rng.randint(1, 50), s])(_seq(rng, 1)),
        "maior_que_todos": lambda: (lambda s: [s[-1] + rng.randint(1, 50), s])(_seq(rng, 1)),
        "igual_ao_primeiro": lambda: (lambda s: [s[0], s])(_seq(rng, 1)),
        "igual_ao_ultimo": lambda: (lambda s: [s[-1], s])(_seq(rng, 1)),
        "presente": presente,
        "ausente_no_meio": ausente_meio,
        "um_elemento": lambda: (lambda s: [s[0] + rng.randint(-1, 1), s])(_seq(rng, 1, 1)),
    }
    for cat, f in especiais.items():
        e += [(cat, f()) for _ in range(20)]
    for _ in range(N_ALEATORIAS):
        e.append(("aleatoria", [rng.randint(-1000, 1000), _seq(rng)]))
    return e
