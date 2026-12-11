import pytest
from codigo.alvo import search


def test_search_menor_que_todos_retorna_zero():
    assert search(-5, (1, 5, 10)) == 0


def test_search_entre_primeiro_e_segundo():
    assert search(3, (1, 5, 10)) == 1


def test_search_entre_segundo_e_terceiro():
    assert search(7, (1, 5, 10)) == 2


def test_search_maior_que_todos_retorna_tamanho():
    assert search(11, (1, 5, 10)) == 3


def test_search_igual_ao_primeiro_elemento():
    assert search(1, (1, 5, 10)) == 0


def test_search_igual_a_elemento_do_meio():
    assert search(5, (1, 5, 10)) == 1


def test_search_igual_ao_ultimo_elemento():
    assert search(10, (1, 5, 10)) == 2


def test_search_tupla_vazia_retorna_zero():
    assert search(42, ()) == 0


def test_search_lista_vazia_retorna_zero():
    assert search(42, []) == 0


def test_search_sequencia_um_elemento_menor():
    assert search(0, (5,)) == 0


def test_search_sequencia_um_elemento_igual():
    assert search(5, (5,)) == 0


def test_search_sequencia_um_elemento_maior():
    assert search(9, (5,)) == 1


def test_search_com_lista_em_vez_de_tupla():
    assert search(4, [1, 2, 3, 5, 8]) == 3


def test_search_com_duplicados_retorna_primeira_posicao():
    assert search(5, [1, 5, 5, 5, 7]) == 1


def test_search_todos_iguais_ao_valor():
    assert search(2, (2, 2, 2)) == 0


def test_search_todos_menores_que_valor_com_duplicados():
    assert search(3, (2, 2, 2)) == 3


def test_search_com_numeros_negativos():
    assert search(-3, (-10, -5, -1, 0, 4)) == 2


def test_search_com_floats():
    assert search(2.5, (1.0, 2.0, 3.0, 4.0)) == 2


def test_search_float_igual_a_elemento():
    assert search(3.0, (1.0, 2.0, 3.0, 4.0)) == 2


def test_search_sequencia_grande_meio():
    seq = tuple(range(0, 1000, 2))
    assert search(501, seq) == 251


def test_search_sequencia_grande_fim():
    seq = list(range(100))
    assert search(1000, seq) == 100


def test_search_sequencia_grande_inicio():
    seq = list(range(100))
    assert search(-1, seq) == 0


def test_search_nao_modifica_lista():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


def test_search_retorna_inteiro():
    resultado = search(3, (1, 5, 10))
    assert isinstance(resultado, int)


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (0, (1, 2, 3, 4, 5), 0),
        (1, (1, 2, 3, 4, 5), 0),
        (2, (1, 2, 3, 4, 5), 1),
        (3, (1, 2, 3, 4, 5), 2),
        (4, (1, 2, 3, 4, 5), 3),
        (5, (1, 2, 3, 4, 5), 4),
        (6, (1, 2, 3, 4, 5), 5),
        (-100, [-50, 0, 50], 0),
        (25, [-50, 0, 50], 2),
        (100, [-50, 0, 50], 3),
    ],
)
def test_search_casos_parametrizados(x, seq, esperado):
    assert search(x, seq) == esperado
