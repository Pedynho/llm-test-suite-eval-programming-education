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


def test_nao_ordena_o_resultado():
    assert remove_extras([9, 1, 8, 1, 9, 2]) == [9, 1, 8, 2]


def test_repeticoes_consecutivas():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_repeticoes_nao_consecutivas():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_retorna_um_objeto_lista():
    assert isinstance(remove_extras([1, 2, 2]), list)


def test_retorna_lista_vazia_como_lista():
    resultado = remove_extras([])
    assert isinstance(resultado, list)
    assert resultado == []


def test_nao_modifica_lista_original():
    original = [5, 2, 1, 2, 3]
    copia = list(original)
    remove_extras(original)
    assert original == copia


def test_retorna_nova_lista_e_nao_a_original():
    original = [1, 2, 3]
    resultado = remove_extras(original)
    assert resultado == [1, 2, 3]
    assert resultado is not original


def test_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_strings_diferenciam_maiusculas():
    assert remove_extras(["a", "A", "a"]) == ["a", "A"]


def test_numeros_negativos_e_zero():
    assert remove_extras([0, -1, 0, -1, 2, -2]) == [0, -1, 2, -2]


def test_floats():
    assert remove_extras([1.5, 2.5, 1.5, 3.0]) == [1.5, 2.5, 3.0]


def test_tipos_mistos():
    assert remove_extras([1, "1", 1, "1", None]) == [1, "1", None]


def test_elementos_nao_hashable_listas():
    assert remove_extras([[1, 2], [3], [1, 2], [3], [4]]) == [[1, 2], [3], [4]]


def test_elementos_nao_hashable_dicionarios():
    assert remove_extras([{"a": 1}, {"b": 2}, {"a": 1}]) == [{"a": 1}, {"b": 2}]


def test_tuplas_como_elementos():
    assert remove_extras([(1, 2), (2, 1), (1, 2)]) == [(1, 2), (2, 1)]


def test_none_repetido():
    assert remove_extras([None, None, 1, None]) == [None, 1]


def test_booleanos():
    assert remove_extras([False, False]) == [False]


def test_lista_grande_com_repeticoes():
    lst = list(range(100)) * 3
    assert remove_extras(lst) == list(range(100))


def test_lista_grande_ordem_reversa():
    lst = list(range(50, 0, -1)) + list(range(1, 51))
    assert remove_extras(lst) == list(range(50, 0, -1))


def test_tamanho_resultado():
    resultado = remove_extras([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
    assert len(resultado) == 4


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([2, 2], [2]),
        ([1, 2, 1], [1, 2]),
        ([10, 20, 30, 20, 10], [10, 20, 30]),
        (["x", "y", "z", "x"], ["x", "y", "z"]),
        ([0, 0, 0, 1], [0, 1]),
        ([5, 4, 3, 2, 1, 1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ],
)
def test_casos_parametrizados(entrada, esperado):
    assert remove_extras(entrada) == esperado
