import bisect
import pytest

from codigo.alvo import search


def test_lista_vazia_retorna_zero():
    assert search(5, []) == 0


def test_tupla_vazia_retorna_zero():
    assert search(5, ()) == 0


def test_elemento_menor_que_todos_retorna_zero():
    assert search(-5, [1, 3, 5, 7]) == 0


def test_elemento_maior_que_todos_retorna_tamanho():
    assert search(10, [1, 3, 5, 7]) == 4


def test_elemento_entre_valores_na_lista():
    assert search(4, [1, 3, 5, 7]) == 2


def test_elemento_igual_ao_primeiro():
    assert search(1, [1, 3, 5, 7]) == 0


def test_elemento_igual_ao_ultimo():
    assert search(7, [1, 3, 5, 7]) == 3


def test_elemento_igual_a_um_do_meio():
    assert search(5, [1, 3, 5, 7]) == 2


def test_funciona_com_tupla():
    assert search(5, (-5, -1, 3, 5, 7, 10)) == 3


def test_tupla_elemento_maior_que_todos():
    assert search(11, (-5, -1, 3, 5, 7, 10)) == 6


def test_tupla_elemento_menor_que_todos():
    assert search(-100, (-5, -1, 3, 5, 7, 10)) == 0


def test_numeros_negativos_entre_valores():
    assert search(-2, (-5, -1, 3, 5, 7, 10)) == 1


def test_lista_com_um_elemento_menor():
    assert search(0, [1]) == 0


def test_lista_com_um_elemento_igual():
    assert search(1, [1]) == 0


def test_lista_com_um_elemento_maior():
    assert search(2, [1]) == 1


def test_duplicatas_retorna_primeira_ocorrencia():
    assert search(3, [1, 3, 3, 3, 5]) == 1


def test_todos_iguais_e_elemento_igual():
    assert search(2, [2, 2, 2, 2]) == 0


def test_todos_iguais_e_elemento_maior():
    assert search(3, [2, 2, 2, 2]) == 4


def test_valores_float():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2


def test_strings_ordenadas():
    assert search("c", ["a", "b", "d", "e"]) == 2


def test_strings_maior_que_todas():
    assert search("z", ["a", "b", "d", "e"]) == 4


def test_nao_modifica_a_lista():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


def test_retorna_inteiro():
    resultado = search(4, [1, 3, 5, 7])
    assert isinstance(resultado, int)


@pytest.mark.parametrize(
    "x, seq",
    [
        (0, [1, 2, 3]),
        (2, [1, 2, 3]),
        (4, [1, 2, 3]),
        (5, [0, 5, 5, 10, 15]),
        (12, list(range(0, 30, 3))),
        (-3, (-10, -5, 0, 5)),
        (100, (-10, -5, 0, 5)),
    ],
)
def test_equivalente_a_bisect_left(x, seq):
    assert search(x, seq) == bisect.bisect_left(seq, x)


def test_varios_valores_em_lista_grande():
    seq = list(range(0, 200, 2))
    for x in range(-5, 205):
        assert search(x, seq) == bisect.bisect_left(seq, x)
