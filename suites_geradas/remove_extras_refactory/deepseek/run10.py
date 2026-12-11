import pytest
from codigo.alvo import remove_extras


def test_lista_vazia():
    assert remove_extras([]) == []


def test_sem_duplicatas():
    assert remove_extras([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_exemplo_enunciado():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_todos_iguais():
    assert remove_extras([7, 7, 7, 7]) == [7]


def test_um_elemento():
    assert remove_extras([42]) == [42]


def test_preserva_ordem_primeira_ocorrencia():
    assert remove_extras([3, 1, 3, 2, 1, 2]) == [3, 1, 2]


def test_duplicatas_adjacentes():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_duplicatas_nao_adjacentes():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_com_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_com_tipos_mistos():
    assert remove_extras([1, "1", 1, "1", 2]) == [1, "1", 2]


def test_com_none():
    assert remove_extras([None, 1, None, 2]) == [None, 1, 2]


def test_nao_altera_lista_original():
    original = [1, 2, 1, 3]
    copia = list(original)
    remove_extras(original)
    assert original == copia


def test_retorna_nova_lista():
    original = [1, 2, 1]
    resultado = remove_extras(original)
    assert resultado is not original


def test_lista_com_negativos():
    assert remove_extras([-1, -2, -1, 0, -2]) == [-1, -2, 0]


def test_lista_grande_com_duplicatas():
    entrada = list(range(100)) + list(range(100))
    assert remove_extras(entrada) == list(range(100))
