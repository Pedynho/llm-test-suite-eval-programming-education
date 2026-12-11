import pytest
from codigo.alvo import search


def test_sequencia_vazia_tupla_retorna_zero():
    assert search(5, ()) == 0


def test_sequencia_vazia_lista_retorna_zero():
    assert search(5, []) == 0


def test_elemento_menor_que_todos_retorna_zero():
    assert search(-5, (1, 5, 10)) == 0


def test_elemento_entre_primeiro_e_segundo():
    assert search(3, (1, 5, 10)) == 1


def test_elemento_igual_ao_do_meio_retorna_sua_posicao():
    assert search(5, (1, 5, 10)) == 1


def test_elemento_igual_ao_ultimo_retorna_indice_do_ultimo():
    assert search(10, (1, 5, 10)) == 2


def test_elemento_igual_ao_primeiro_retorna_zero():
    assert search(1, (1, 5, 10)) == 0


def test_elemento_maior_que_todos_retorna_tamanho():
    assert search(100, (1, 5, 10)) == 3


def test_elemento_maior_que_todos_sequencia_longa():
    assert search(42, (-5, 1, 3, 5, 7, 10)) == 6


def test_elemento_entre_valores_sequencia_longa():
    assert search(6, (-5, 1, 3, 5, 7, 10)) == 4


def test_funciona_com_lista():
    assert search(3, [1, 5, 10]) == 1
    assert search(100, [1, 5, 10]) == 3
    assert search(-5, [1, 5, 10]) == 0


def test_numeros_negativos():
    assert search(-7, (-10, -8, -6, -4)) == 2
    assert search(-11, (-10, -8, -6, -4)) == 0
    assert search(-1, (-10, -8, -6, -4)) == 4


def test_valores_float():
    assert search(2.5, (1.0, 2.0, 3.0)) == 2
    assert search(2.0, (1.0, 2.0, 3.0)) == 1
    assert search(0.5, [1.0, 2.0, 3.0]) == 0


def test_duplicados_retorna_primeira_ocorrencia():
    assert search(5, (1, 5, 5, 5, 10)) == 1
    assert search(2, (2, 2, 2)) == 0


def test_duplicados_maior_que_todos():
    assert search(3, (2, 2, 2)) == 3


def test_sequencia_de_um_elemento():
    assert search(0, (1,)) == 0
    assert search(1, (1,)) == 0
    assert search(2, (1,)) == 1


def test_strings_ordenadas():
    assert search("c", ("a", "b", "d", "e")) == 2
    assert search("a", ("a", "b", "d", "e")) == 0
    assert search("z", ["a", "b", "d", "e"]) == 4


def test_nao_modifica_lista_original():
    seq = [1, 3, 5, 7]
    copia = list(seq)
    search(4, seq)
    assert seq == copia


def test_retorno_e_inteiro():
    resultado = search(4, (1, 3, 5, 7))
    assert isinstance(resultado, int)
    assert resultado == 2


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
        (15, [10, 20, 30, 40], 1),
        (35, [10, 20, 30, 40], 3),
        (40, [10, 20, 30, 40], 3),
        (41, [10, 20, 30, 40], 4),
    ],
)
def test_parametrizado_posicoes_diversas(x, seq, esperado):
    assert search(x, seq) == esperado


def test_sequencia_grande():
    seq = list(range(0, 2000, 2))
    assert search(999, seq) == 500
    assert search(1000, seq) == 500
    assert search(5000, seq) == 1000
    assert search(-1, seq) == 0
