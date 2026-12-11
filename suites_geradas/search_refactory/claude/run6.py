import bisect
import random

import pytest

from codigo.alvo import search


def test_search_sequencia_vazia_tupla_retorna_zero():
    assert search(5, ()) == 0


def test_search_sequencia_vazia_lista_retorna_zero():
    assert search(5, []) == 0


def test_search_valor_menor_que_todos_retorna_zero():
    assert search(-5, (1, 5, 10)) == 0


def test_search_valor_maior_que_todos_retorna_tamanho():
    assert search(100, (-1, 5, 10)) == 3


def test_search_valor_no_meio_tupla():
    assert search(-1, (-5, -1, 3, 5, 7, 10)) == 1


def test_search_valor_ausente_no_meio_tupla():
    assert search(4, (-5, -1, 3, 5, 7, 10)) == 3


def test_search_valor_ausente_no_meio_lista():
    assert search(6, [1, 3, 5, 7, 9]) == 3


def test_search_valor_igual_ao_primeiro_elemento():
    assert search(1, (1, 2, 3)) == 0


def test_search_valor_igual_ao_ultimo_elemento():
    assert search(3, (1, 2, 3)) == 2


def test_search_valor_igual_a_elemento_do_meio():
    assert search(5, [1, 3, 5, 7, 9]) == 2


def test_search_duplicatas_retorna_primeira_posicao():
    assert search(2, (1, 2, 2, 2, 3)) == 1


def test_search_todos_elementos_iguais_ao_valor():
    assert search(4, [4, 4, 4, 4]) == 0


def test_search_todos_elementos_menores_iguais_duplicados():
    assert search(5, [4, 4, 4, 4]) == 4


def test_search_um_elemento_valor_menor():
    assert search(0, (1,)) == 0


def test_search_um_elemento_valor_igual():
    assert search(1, (1,)) == 0


def test_search_um_elemento_valor_maior():
    assert search(2, [1]) == 1


def test_search_numeros_negativos():
    assert search(-3, (-10, -7, -4, -2, 0)) == 3


def test_search_numeros_float():
    assert search(2.5, (1.0, 2.0, 3.0, 4.0)) == 2


def test_search_mistura_int_float():
    assert search(2, [0.5, 1.5, 2.0, 2.5]) == 2


def test_search_retorna_inteiro():
    resultado = search(3, (1, 2, 4))
    assert isinstance(resultado, int)
    assert resultado == 2


def test_search_nao_modifica_lista_original():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


def test_search_strings_ordenadas():
    assert search("c", ("a", "b", "d", "e")) == 2


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (-5, (-5, -1, 3, 5, 7, 10), 0),
        (-6, (-5, -1, 3, 5, 7, 10), 0),
        (10, (-5, -1, 3, 5, 7, 10), 5),
        (11, (-5, -1, 3, 5, 7, 10), 6),
        (0, (-5, -1, 3, 5, 7, 10), 2),
        (7, [-5, -1, 3, 5, 7, 10], 4),
        (8, [-5, -1, 3, 5, 7, 10], 5),
    ],
)
def test_search_casos_parametrizados(x, seq, esperado):
    assert search(x, seq) == esperado


def test_search_equivale_bisect_left_aleatorio_listas():
    rng = random.Random(12345)
    for _ in range(300):
        tamanho = rng.randint(0, 20)
        seq = sorted(rng.randint(-30, 30) for _ in range(tamanho))
        x = rng.randint(-35, 35)
        assert search(x, seq) == bisect.bisect_left(seq, x)


def test_search_equivale_bisect_left_aleatorio_tuplas():
    rng = random.Random(54321)
    for _ in range(300):
        tamanho = rng.randint(0, 20)
        seq = tuple(sorted(rng.randint(-10, 10) for _ in range(tamanho)))
        x = rng.randint(-12, 12)
        assert search(x, seq) == bisect.bisect_left(seq, x)


def test_search_sequencia_grande():
    seq = list(range(0, 2000, 2))
    assert search(999, seq) == 500
    assert search(1000, seq) == 500
    assert search(5000, seq) == 1000
    assert search(-1, seq) == 0
