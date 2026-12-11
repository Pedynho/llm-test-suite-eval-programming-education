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
    assert remove_extras([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_repeticoes_consecutivas():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_repeticoes_nao_consecutivas():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_nao_ordena_resultado():
    assert remove_extras([9, 3, 7, 3, 9, 1]) == [9, 3, 7, 1]


def test_numeros_negativos_e_zero():
    assert remove_extras([0, -1, 0, -1, 2, -3]) == [0, -1, 2, -3]


def test_lista_de_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_strings_diferenciam_maiusculas_e_minusculas():
    assert remove_extras(["A", "a", "A"]) == ["A", "a"]


def test_elementos_nao_hashaveis_listas():
    assert remove_extras([[1, 2], [3], [1, 2], [3], [4]]) == [[1, 2], [3], [4]]


def test_tipos_mistos():
    assert remove_extras(["1", 1, "1", 2.5, 2.5]) == ["1", 1, 2.5]


def test_retorna_lista():
    resultado = remove_extras([1, 2, 2])
    assert isinstance(resultado, list)


def test_retorna_nova_lista_e_nao_modifica_original():
    original = [5, 2, 1, 2, 3]
    copia = list(original)
    resultado = remove_extras(original)
    assert original == copia
    assert resultado is not original


def test_retorna_nova_lista_mesmo_sem_repeticoes():
    original = [1, 2, 3]
    resultado = remove_extras(original)
    assert resultado == [1, 2, 3]
    assert resultado is not original


def test_elemento_repetido_no_final():
    assert remove_extras([1, 2, 3, 1]) == [1, 2, 3]


def test_lista_grande():
    entrada = list(range(100)) * 3
    assert remove_extras(entrada) == list(range(100))


def test_none_como_elemento():
    assert remove_extras([None, 1, None, 2]) == [None, 1, 2]
