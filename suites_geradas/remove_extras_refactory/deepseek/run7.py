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


def test_duplicatas_consecutivas():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_duplicatas_intercaladas():
    assert remove_extras([1, 2, 1, 3, 2, 4, 3]) == [1, 2, 3, 4]


def test_preserva_ordem_primeira_ocorrencia():
    assert remove_extras([3, 1, 3, 2, 1, 2]) == [3, 1, 2]


def test_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_tipos_mistos():
    assert remove_extras([1, "1", 1, "1", 2]) == [1, "1", 2]


def test_nao_modifica_entrada():
    entrada = [1, 2, 1, 3, 2]
    copia = list(entrada)
    remove_extras(entrada)
    assert entrada == copia


def test_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_extras(entrada)
    assert resultado is not entrada


def test_lista_grande():
    assert remove_extras(list(range(100)) + list(range(100))) == list(range(100))


def test_elementos_falsy():
    assert remove_extras([0, 0, 1, "", "", None, None, False, False]) == [0, 1, "", None, False]
