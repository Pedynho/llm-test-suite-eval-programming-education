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
    assert remove_extras([4, 4, 4, 4, 4]) == [4]


def test_preserva_ordem_da_primeira_ocorrencia():
    assert remove_extras([3, 1, 3, 2, 1, 3]) == [3, 1, 2]


def test_ordem_nao_e_ordenada_automaticamente():
    assert remove_extras([9, 1, 8, 1, 2, 9]) == [9, 1, 8, 2]


def test_repeticoes_consecutivas():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_repeticoes_nao_consecutivas():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_repeticao_no_final():
    assert remove_extras([10, 20, 30, 10]) == [10, 20, 30]


def test_numeros_negativos_e_zero():
    assert remove_extras([0, -1, 0, -1, -2, 5]) == [0, -1, -2, 5]


def test_numeros_float():
    assert remove_extras([1.5, 2.5, 1.5, 3.0]) == [1.5, 2.5, 3.0]


def test_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_strings_sensivel_a_maiusculas():
    assert remove_extras(["A", "a", "A", "b"]) == ["A", "a", "b"]


def test_tipos_mistos():
    assert remove_extras([1, "1", 1, "1", None, None]) == [1, "1", None]


def test_elementos_nao_hashable_listas():
    assert remove_extras([[1, 2], [3], [1, 2], [3], [4]]) == [[1, 2], [3], [4]]


def test_retorna_um_objeto_lista():
    resultado = remove_extras([1, 2, 2])
    assert isinstance(resultado, list)


def test_retorna_nova_lista_e_nao_a_original():
    original = [1, 2, 3]
    resultado = remove_extras(original)
    assert resultado is not original


def test_nao_modifica_lista_original():
    original = [5, 2, 1, 2, 3, 5]
    copia = copy.deepcopy(original)
    remove_extras(original)
    assert original == copia


def test_lista_grande_com_muitas_repeticoes():
    lst = [i % 10 for i in range(1000)]
    assert remove_extras(lst) == list(range(10))


def test_comprimento_do_resultado():
    assert len(remove_extras([1, 2, 1, 2, 1, 2, 3])) == 3


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([2, 2], [2]),
        ([1, 2, 1], [1, 2]),
        ([True, False, True], [True, False]),
        (["x", "y", "z", "x"], ["x", "y", "z"]),
        ([(1, 2), (1, 2), (2, 1)], [(1, 2), (2, 1)]),
    ],
)
def test_casos_diversos(entrada, esperado):
    assert remove_extras(entrada) == esperado
