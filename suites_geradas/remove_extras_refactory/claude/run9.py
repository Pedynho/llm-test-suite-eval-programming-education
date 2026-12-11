import copy
import pytest

from codigo.alvo import remove_extras


def test_exemplo_do_enunciado():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_lista_vazia_retorna_lista_vazia():
    assert remove_extras([]) == []


def test_lista_com_um_elemento():
    assert remove_extras([7]) == [7]


def test_lista_sem_repeticoes_permanece_igual():
    assert remove_extras([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_todos_elementos_iguais():
    assert remove_extras([4, 4, 4, 4]) == [4]


def test_preserva_ordem_da_primeira_ocorrencia():
    assert remove_extras([3, 1, 3, 2, 1, 3]) == [3, 1, 2]


def test_preserva_ordem_nao_ordenada():
    assert remove_extras([9, 8, 7, 8, 9, 6]) == [9, 8, 7, 6]


def test_repeticoes_consecutivas():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_repeticoes_nao_consecutivas():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_ultimo_elemento_repete_o_primeiro():
    assert remove_extras([10, 20, 30, 10]) == [10, 20, 30]


def test_numeros_negativos_e_zero():
    assert remove_extras([0, -1, 0, -2, -1, 5]) == [0, -1, -2, 5]


def test_numeros_float():
    assert remove_extras([1.5, 2.5, 1.5, 3.0]) == [1.5, 2.5, 3.0]


def test_lista_de_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_strings_diferenciam_maiusculas_e_minusculas():
    assert remove_extras(["a", "A", "a", "A"]) == ["a", "A"]


def test_tipos_mistos_distintos():
    assert remove_extras([1, "1", 1, "1", None, None]) == [1, "1", None]


def test_elementos_nao_hashaveis_listas():
    assert remove_extras([[1, 2], [3], [1, 2], [3], [4]]) == [[1, 2], [3], [4]]


def test_tuplas_como_elementos():
    assert remove_extras([(1, 2), (2, 1), (1, 2)]) == [(1, 2), (2, 1)]


def test_retorna_uma_lista():
    resultado = remove_extras([1, 2, 2])
    assert isinstance(resultado, list)


def test_nao_modifica_a_lista_original():
    original = [5, 2, 1, 2, 3]
    copia = copy.deepcopy(original)
    remove_extras(original)
    assert original == copia


def test_retorna_nova_lista_e_nao_a_original():
    original = [1, 2, 3]
    resultado = remove_extras(original)
    assert resultado == [1, 2, 3]
    assert resultado is not original


def test_retorna_nova_lista_vazia_e_nao_a_original():
    original = []
    resultado = remove_extras(original)
    assert resultado == []
    assert resultado is not original


def test_lista_grande_com_muitas_repeticoes():
    entrada = [i % 10 for i in range(200)]
    assert remove_extras(entrada) == list(range(10))


def test_lista_grande_ordem_reversa():
    entrada = list(range(50, 0, -1)) * 3
    assert remove_extras(entrada) == list(range(50, 0, -1))


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([2, 2], [2]),
        ([1, 2, 1], [1, 2]),
        ([True, False, True], [True, False]),
        (["x", "y", "z", "x"], ["x", "y", "z"]),
        ([None], [None]),
    ],
)
def test_casos_parametrizados(entrada, esperado):
    assert remove_extras(entrada) == esperado
