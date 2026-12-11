import pytest
from codigo.alvo import search


def test_valor_maior_que_todos_retorna_tamanho_da_tupla():
    assert search(42, (-5, 1, 3, 5, 7, 10)) == 6


def test_valor_menor_que_todos_retorna_zero():
    assert search(-5, (1, 5, 10)) == 0


def test_valor_entre_primeiro_e_segundo_elemento():
    assert search(3, (1, 5, 10)) == 1


def test_valor_igual_a_elemento_retorna_indice_do_elemento():
    assert search(5, (1, 5, 10)) == 1


def test_valor_entre_segundo_e_terceiro_elemento():
    assert search(7, [1, 5, 10]) == 2


def test_valor_igual_ao_ultimo_elemento():
    assert search(10, [1, 5, 10]) == 2


def test_valor_igual_ao_primeiro_elemento():
    assert search(1, (1, 5, 10)) == 0


def test_sequencia_vazia_tupla_retorna_zero():
    assert search(5, ()) == 0


def test_sequencia_vazia_lista_retorna_zero():
    assert search(5, []) == 0


def test_sequencia_unitaria_valor_menor():
    assert search(3, (5,)) == 0


def test_sequencia_unitaria_valor_igual():
    assert search(5, (5,)) == 0


def test_sequencia_unitaria_valor_maior():
    assert search(7, (5,)) == 1


def test_duplicatas_retorna_primeira_ocorrencia():
    assert search(3, (1, 3, 3, 3, 5)) == 1


def test_duplicatas_valor_entre_grupos():
    assert search(4, (1, 3, 3, 3, 5, 5)) == 4


def test_numeros_negativos():
    assert search(-3, [-10, -7, -4, -2, 0]) == 3


def test_numeros_float():
    assert search(2.5, (1.0, 2.0, 3.0, 4.0)) == 2


def test_funciona_com_lista_e_tupla_igualmente():
    seq = [-5, 1, 3, 5, 7, 10]
    for x in range(-7, 13):
        assert search(x, seq) == search(x, tuple(seq))


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (-100, (-5, 1, 3, 5, 7, 10), 0),
        (-5, (-5, 1, 3, 5, 7, 10), 0),
        (0, (-5, 1, 3, 5, 7, 10), 1),
        (2, (-5, 1, 3, 5, 7, 10), 2),
        (4, (-5, 1, 3, 5, 7, 10), 3),
        (6, (-5, 1, 3, 5, 7, 10), 4),
        (8, (-5, 1, 3, 5, 7, 10), 5),
        (10, (-5, 1, 3, 5, 7, 10), 5),
        (11, (-5, 1, 3, 5, 7, 10), 6),
    ],
)
def test_varias_posicoes_de_insercao(x, seq, esperado):
    assert search(x, seq) == esperado


def test_sequencia_de_strings():
    assert search("c", ["a", "b", "d", "e"]) == 2


def test_nao_modifica_a_lista_original():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


def test_retorna_inteiro():
    resultado = search(4, (1, 3, 5))
    assert isinstance(resultado, int)


def test_sequencia_grande():
    seq = list(range(0, 2000, 2))
    assert search(999, seq) == 500
    assert search(1000, seq) == 500
    assert search(5000, seq) == 1000
