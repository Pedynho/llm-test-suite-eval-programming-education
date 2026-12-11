import pytest
from codigo.alvo import search


def test_sequencia_vazia_tupla_retorna_zero():
    assert search(3, ()) == 0


def test_sequencia_vazia_lista_retorna_zero():
    assert search(-100, []) == 0


def test_valor_menor_que_todos_retorna_zero():
    assert search(-5, (1, 5, 10)) == 0


def test_valor_entre_primeiro_e_segundo_elemento():
    assert search(3, (1, 5, 10)) == 1


def test_valor_entre_segundo_e_terceiro_elemento_em_lista():
    assert search(7, [1, 5, 10]) == 2


def test_valor_igual_ao_primeiro_elemento():
    assert search(1, (1, 5, 10)) == 0


def test_valor_igual_a_elemento_do_meio():
    assert search(5, (1, 5, 10)) == 1


def test_valor_igual_ao_ultimo_elemento():
    assert search(10, (1, 5, 10)) == 2


def test_valor_maior_que_todos_retorna_tamanho():
    assert search(100, (1, 5, 10)) == 3


def test_valor_maior_que_todos_em_lista_retorna_tamanho():
    assert search(11, [1, 5, 10]) == 3


def test_sequencia_com_um_elemento_valor_menor():
    assert search(0, (4,)) == 0


def test_sequencia_com_um_elemento_valor_igual():
    assert search(4, [4]) == 0


def test_sequencia_com_um_elemento_valor_maior():
    assert search(9, (4,)) == 1


def test_elementos_duplicados_retorna_primeira_ocorrencia():
    assert search(5, (1, 5, 5, 5, 10)) == 1


def test_todos_elementos_iguais_e_valor_igual():
    assert search(2, [2, 2, 2, 2]) == 0


def test_todos_elementos_iguais_e_valor_maior():
    assert search(3, (2, 2, 2, 2)) == 4


def test_numeros_negativos():
    assert search(-3, (-10, -5, -1, 0, 4)) == 2


def test_valor_negativo_igual_a_elemento():
    assert search(-5, [-10, -5, -1, 0, 4]) == 1


def test_numeros_float():
    assert search(2.5, (1.0, 2.0, 3.0, 4.0)) == 2


def test_float_entre_inteiros():
    assert search(4.9, [1, 5, 10]) == 1


def test_sequencia_longa_range():
    seq = tuple(range(0, 100, 2))
    assert search(51, seq) == 26
    assert search(50, seq) == 25
    assert search(1000, seq) == len(seq)
    assert search(-1, seq) == 0


def test_strings_ordenadas():
    assert search("c", ("a", "b", "d", "e")) == 2


def test_retorno_e_inteiro():
    resultado = search(7, (1, 5, 10))
    assert isinstance(resultado, int)


def test_nao_modifica_lista_original():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (-5, (1, 5, 10), 0),
        (3, (1, 5, 10), 1),
        (7, [1, 5, 10], 2),
        (5, (1, 5, 10), 1),
        (10, (1, 5, 10), 2),
        (-100, (), 0),
        (100, (1, 5, 10), 3),
        (0, (0, 0, 1), 0),
        (1, (0, 0, 1), 2),
        (2, (0, 0, 1), 3),
    ],
)
def test_casos_parametrizados(x, seq, esperado):
    assert search(x, seq) == esperado
