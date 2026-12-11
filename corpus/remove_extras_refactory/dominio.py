"""Dominio de entradas do oraculo diferencial (abordagem b) para remove_extras.

Arquivo ESCRITO PELOS PESQUISADORES (confiavel), nao pelo aluno nem pelo LLM.
Cada entrada e (categoria, [lst]). A submissao e considerada correta se, em
TODAS as entradas, devolve o mesmo valor que a referencia (comparacao por
repr: a ordem da primeira ocorrencia importa, como no exemplo do enunciado).

Decisoes de dominio (revisar com o orientador):
  - lst: lista de inteiros, tamanho 0 a 15 (lista vazia DENTRO: esta nos
    testes oficiais). O enunciado diz so "a list"; os exemplos e os testes
    oficiais usam inteiros, entao outros tipos ficam FORA.
  - Valores em [-1000, 1000]; categorias com faixa estreita forcam repeticoes.
  - O enunciado diz "returns a new list": a submissao tambem precisa devolver
    um objeto lista novo e deixar a lista recebida intacta (EXIGE_NOVA_LISTA).
    Ate 01/12/2026 isso nao era verificado.
Principio (decisao do autor, 01/12/2026): o dominio se restringe ao que o
enunciado cita explicitamente; nada alem disso e exigido ou testado.
"""
import random

FUNCAO = "remove_extras"
SEMENTE = 20261116
EXIGE_NOVA_LISTA = True
N_ALEATORIAS = 300

OFICIAIS = [  # os casos ans/ do Refactory (3 distintos + vazia)
    [[1, 1, 1, 2, 3]], [[1, 5, 1, 1, 3, 2]], [[]], [[3, 4, 5, 1, 3]],
]


def _lista(rng, lo, hi, n_min=0, n_max=15):
    return [rng.randint(lo, hi) for _ in range(rng.randint(n_min, n_max))]


def gerar_entradas():
    rng = random.Random(SEMENTE)
    e = [("oficial", x) for x in OFICIAIS]
    especiais = {
        "sem_repetidos": lambda: [rng.sample(range(-1000, 1001), rng.randint(1, 15))],
        "muitos_repetidos": lambda: [_lista(rng, -3, 3, 4, 15)],
        "todos_iguais": lambda: [[rng.randint(-1000, 1000)] * rng.randint(2, 15)],
        "repetido_no_fim": lambda: (lambda l: [l + [rng.choice(l)]])(
            rng.sample(range(-1000, 1001), rng.randint(1, 14))),
        "repetidos_adjacentes": lambda: [[v for v in rng.sample(range(-1000, 1001), rng.randint(1, 7))
                                          for _ in range(2)]],
        "so_negativos": lambda: [_lista(rng, -10, -1, 1, 15)],
        "um_elemento": lambda: [[rng.randint(-1000, 1000)]],
    }
    for cat, f in especiais.items():
        e += [(cat, f()) for _ in range(20)]
    for _ in range(N_ALEATORIAS):
        e.append(("aleatoria", [_lista(rng, -20, 20)]))
    return e
