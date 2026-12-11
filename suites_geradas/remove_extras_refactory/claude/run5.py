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
    assert remove_extras([3, 1, 3, 2, 1, 4]) == [3, 1, 2, 4]


def test_repeticoes_consecutivas():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_repeticoes_nao_consecutivas():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_ordem_decrescente_nao_e_ordenada():
    assert remove_extras([9, 8, 7, 9, 8]) == [9, 8, 7]


def test_numeros_negativos_e_zero():
    assert remove_extras([0, -1, 0, -2, -1, 5]) == [0, -1, -2, 5]


def test_lista_de_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_strings_diferenciam_maiusculas():
    assert remove_extras(["A", "a", "A"]) == ["A", "a"]


def test_numeros_float():
    assert remove_extras([1.5, 2.5, 1.5, 3.0]) == [1.5, 2.5, 3.0]


def test_valores_none():
    assert remove_extras([None, 1, None, 2]) == [None, 1, 2]


def test_tuplas_como_elementos():
    assert remove_extras([(1, 2), (3, 4), (1, 2)]) == [(1, 2), (3, 4)]


def test_tipos_mistos_distintos():
    assert remove_extras(["1", 1, "1", 2]) == ["1", 1, 2]


def test_retorna_um_objeto_lista():
    resultado = remove_extras([1, 2, 2])
    assert isinstance(resultado, list)


def test_retorna_nova_lista_e_nao_a_original():
    original = [1, 2, 3]
    resultado = remove_extras(original)
    assert resultado is not original


def test_nao_modifica_lista_original():
    original = [5, 2, 1, 2, 3]
    copia = list(original)
    remove_extras(original)
    assert original == copia


def test_lista_grande_com_muitas_repeticoes():
    entrada = [i % 10 for i in range(1000)]
    assert remove_extras(entrada) == list(range(10))


def test_elemento_repetido_no_final():
    assert remove_extras([1, 2, 3, 1]) == [1, 2, 3]


def test_tamanho_do_resultado():
    assert len(remove_extras([1, 2, 2, 3, 3, 3])) == 3
