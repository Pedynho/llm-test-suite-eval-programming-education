import pytest
from codigo.alvo import search


def test_x_menor_que_todos_retorna_zero():
    assert search(-5, (1, 5, 10)) == 0


def test_x_entre_primeiro_e_segundo_elemento():
    assert search(3, (1, 5, 10)) == 1


def test_x_entre_segundo_e_terceiro_elemento():
    assert search(7, (1, 5, 10)) == 2


def test_x_maior_que_todos_retorna_tamanho():
    assert search(15, (1, 5, 10)) == 3


def test_x_igual_ao_primeiro_elemento():
    assert search(1, (1, 5, 10)) == 0


def test_x_igual_a_elemento_do_meio():
    assert search(5, (1, 5, 10)) == 1


def test_x_igual_ao_ultimo_elemento():
    assert search(10, (1, 5, 10)) == 2


def test_tupla_vazia_retorna_zero():
    assert search(42, ()) == 0


def test_lista_vazia_retorna_zero():
    assert search(42, []) == 0


def test_funciona_com_lista():
    assert search(4, [1, 2, 3, 5, 8]) == 3


def test_lista_com_um_elemento_x_menor():
    assert search(0, [1]) == 0


def test_lista_com_um_elemento_x_igual():
    assert search(1, [1]) == 0


def test_lista_com_um_elemento_x_maior():
    assert search(2, [1]) == 1


def test_duplicatas_retorna_primeira_ocorrencia():
    assert search(5, [1, 5, 5, 5, 7]) == 1


def test_duplicatas_x_entre_valores():
    assert search(6, [1, 5, 5, 5, 7]) == 4


def test_numeros_negativos():
    assert search(-3, [-10, -5, -1, 0, 4]) == 2


def test_numeros_float():
    assert search(2.5, (1.0, 2.0, 3.0, 4.0)) == 2


def test_float_igual_a_elemento():
    assert search(2.0, (1.0, 2.0, 3.0)) == 1


def test_sequencia_grande_x_no_final():
    seq = list(range(0, 1000, 2))
    assert search(999, seq) == 500


def test_sequencia_grande_x_no_meio():
    seq = list(range(0, 1000, 2))
    assert search(501, seq) == 251


def test_sequencia_grande_x_par_existente():
    seq = list(range(0, 1000, 2))
    assert search(500, seq) == 250


def test_strings_ordenadas():
    assert search("c", ["a", "b", "d", "e"]) == 2


def test_strings_igual_a_elemento():
    assert search("b", ("a", "b", "c")) == 1


def test_retorna_inteiro():
    resultado = search(3, (1, 5, 10))
    assert isinstance(resultado, int)


def test_nao_modifica_lista_original():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (-100, (-7, 1, 5, 7, 11), 0),
        (0, (-7, 1, 5, 7, 11), 1),
        (6, (-7, 1, 5, 7, 11), 3),
        (11, (-7, 1, 5, 7, 11), 4),
        (12, (-7, 1, 5, 7, 11), 5),
        (-7, (-7, 1, 5, 7, 11), 0),
        (100, [], 0),
    ],
)
def test_casos_parametrizados(x, seq, esperado):
    assert search(x, seq) == esperado
