import pytest
from codigo.alvo import search


def test_lista_vazia_retorna_zero():
    assert search(5, []) == 0


def test_tupla_vazia_retorna_zero():
    assert search(5, ()) == 0


def test_valor_menor_que_todos_retorna_zero():
    assert search(-5, [1, 5, 10]) == 0


def test_valor_maior_que_todos_retorna_tamanho():
    assert search(42, [1, 5, 10]) == 3


def test_valor_entre_elementos_retorna_posicao_de_insercao():
    assert search(3, [1, 5, 10]) == 1


def test_valor_entre_ultimos_elementos():
    assert search(7, [1, 5, 10]) == 2


def test_valor_igual_ao_primeiro_elemento():
    assert search(1, [1, 5, 10]) == 0


def test_valor_igual_a_elemento_do_meio():
    assert search(5, [1, 5, 10]) == 1


def test_valor_igual_ao_ultimo_elemento():
    assert search(10, [1, 5, 10]) == 2


def test_tupla_valor_no_meio():
    assert search(-5, (-7, 6, 7, 8, 9)) == 1


def test_tupla_valor_maior_que_todos():
    assert search(100, (-7, 6, 7, 8, 9)) == 5


def test_tupla_valor_menor_que_todos():
    assert search(-100, (-7, 6, 7, 8, 9)) == 0


def test_tupla_valor_igual_a_elemento():
    assert search(7, (-7, 6, 7, 8, 9)) == 2


def test_elementos_duplicados_retorna_primeira_ocorrencia():
    assert search(5, [1, 5, 5, 5, 10]) == 1


def test_todos_elementos_iguais_e_valor_igual():
    assert search(3, [3, 3, 3]) == 0


def test_todos_elementos_iguais_e_valor_maior():
    assert search(4, [3, 3, 3]) == 3


def test_lista_com_um_elemento_valor_menor():
    assert search(0, [1]) == 0


def test_lista_com_um_elemento_valor_igual():
    assert search(1, [1]) == 0


def test_lista_com_um_elemento_valor_maior():
    assert search(2, [1]) == 1


def test_numeros_negativos():
    assert search(-3, [-10, -5, -1, 0, 4]) == 2


def test_valores_float():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2


def test_float_igual_a_elemento():
    assert search(3.0, [1.0, 2.0, 3.0, 4.0]) == 2


def test_lista_grande_valor_no_meio():
    seq = list(range(0, 1000, 2))
    assert search(501, seq) == 251


def test_lista_grande_valor_maior_que_todos():
    seq = list(range(0, 1000, 2))
    assert search(5000, seq) == len(seq)


@pytest.mark.parametrize(
    "x, seq, esperado",
    [
        (-5, (1, 5, 10), 0),
        (3, (1, 5, 10), 1),
        (5, (1, 5, 10), 1),
        (7, (1, 5, 10), 2),
        (10, (1, 5, 10), 2),
        (11, (1, 5, 10), 3),
        (0, [0], 0),
        (6, [1, 2, 3, 4, 5, 6, 7], 5),
    ],
)
def test_casos_parametrizados(x, seq, esperado):
    assert search(x, seq) == esperado


def test_retorno_e_inteiro():
    resultado = search(3, [1, 5, 10])
    assert isinstance(resultado, int)


def test_nao_modifica_lista_original():
    seq = [1, 5, 10]
    copia = list(seq)
    search(3, seq)
    assert seq == copia
