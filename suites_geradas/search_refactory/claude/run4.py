import bisect
import random

import pytest

from codigo.alvo import search


def test_search_lista_vazia_retorna_zero():
    assert search(5, []) == 0


def test_search_tupla_vazia_retorna_zero():
    assert search(5, ()) == 0


def test_search_elemento_menor_que_todos_retorna_zero():
    assert search(-5, [1, 5, 10]) == 0


def test_search_elemento_maior_que_todos_retorna_tamanho():
    assert search(20, [1, 5, 10]) == 3


def test_search_elemento_no_meio_lista():
    assert search(3, [1, 5, 10]) == 1


def test_search_elemento_entre_segundo_e_terceiro():
    assert search(7, [1, 5, 10]) == 2


def test_search_elemento_igual_ao_primeiro():
    assert search(1, [1, 5, 10]) == 0


def test_search_elemento_igual_ao_do_meio():
    assert search(5, [1, 5, 10]) == 1


def test_search_elemento_igual_ao_ultimo():
    assert search(10, [1, 5, 10]) == 2


def test_search_exemplo_classico_tupla():
    assert search(-5, (1, 5, 10)) == 0
    assert search(3, (1, 5, 10)) == 1
    assert search(5, (1, 5, 10)) == 1
    assert search(7, (1, 5, 10)) == 2
    assert search(10, (1, 5, 10)) == 2
    assert search(15, (1, 5, 10)) == 3


def test_search_exemplo_classico_lista_maior():
    seq = [-5, -1, 3, 5, 7, 10]
    assert search(-6, seq) == 0
    assert search(-5, seq) == 0
    assert search(-2, seq) == 1
    assert search(0, seq) == 2
    assert search(4, seq) == 3
    assert search(6, seq) == 4
    assert search(8, seq) == 5
    assert search(11, seq) == 6


def test_search_um_elemento_menor():
    assert search(0, [5]) == 0


def test_search_um_elemento_igual():
    assert search(5, [5]) == 0


def test_search_um_elemento_maior():
    assert search(9, [5]) == 1


def test_search_duplicatas_retorna_primeira_ocorrencia():
    assert search(3, [1, 3, 3, 3, 7]) == 1


def test_search_todos_iguais_ao_procurado():
    assert search(2, [2, 2, 2, 2]) == 0


def test_search_todos_iguais_menores_que_procurado():
    assert search(5, [2, 2, 2, 2]) == 4


def test_search_numeros_negativos():
    assert search(-3, [-10, -7, -4, -1]) == 3
    assert search(-4, [-10, -7, -4, -1]) == 2


def test_search_numeros_float():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2
    assert search(0.5, [1.0, 2.0, 3.0]) == 0
    assert search(3.0, [1.0, 2.0, 3.0]) == 2


def test_search_strings_ordenadas():
    assert search("c", ["a", "b", "d", "e"]) == 2
    assert search("a", ["a", "b", "d"]) == 0
    assert search("z", ["a", "b", "d"]) == 3


def test_search_retorna_inteiro():
    resultado = search(3, [1, 2, 4])
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


def test_search_nao_modifica_lista_original():
    seq = [1, 4, 6, 9]
    copia = list(seq)
    search(5, seq)
    assert seq == copia


def test_search_lista_grande():
    seq = list(range(0, 2000, 2))
    assert search(1001, seq) == 501
    assert search(1000, seq) == 500
    assert search(5000, seq) == 1000


def test_search_compara_com_bisect_left_aleatorio():
    rng = random.Random(12345)
    for _ in range(300):
        tamanho = rng.randint(0, 20)
        seq = sorted(rng.randint(-30, 30) for _ in range(tamanho))
        x = rng.randint(-35, 35)
        assert search(x, seq) == bisect.bisect_left(seq, x)
        assert search(x, tuple(seq)) == bisect.bisect_left(seq, x)


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (0, [1, 2, 3], 0),
        (1, [1, 2, 3], 0),
        (2, [1, 2, 3], 1),
        (3, [1, 2, 3], 2),
        (4, [1, 2, 3], 3),
        (6, (1, 3, 5, 7), 3),
        (8, (1, 3, 5, 7), 4),
    ],
)
def test_search_parametrizado(x, seq, esperado):
    assert search(x, seq) == esperado
