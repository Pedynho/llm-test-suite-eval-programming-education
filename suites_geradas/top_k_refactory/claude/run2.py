import ast
import inspect
import random

import pytest

from codigo.alvo import top_k


def chamar(lst, k):
    return top_k(list(lst), k)


def test_exemplo_basico_retorna_maiores_em_ordem_decrescente():
    assert chamar([1, 5, 3, 9, 2], 3) == [9, 5, 3]


def test_retorno_e_uma_lista():
    resultado = chamar([4, 1, 7], 2)
    assert isinstance(resultado, list)


def test_k_igual_a_um_retorna_apenas_o_maximo():
    assert chamar([3, 8, 1, 6], 1) == [8]


def test_k_igual_a_zero_retorna_lista_vazia():
    assert chamar([3, 8, 1, 6], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_inteira_decrescente():
    assert chamar([3, 1, 4, 1, 5, 9, 2, 6], 8) == [9, 6, 5, 4, 3, 2, 1, 1]


def test_lista_com_um_elemento():
    assert chamar([42], 1) == [42]


def test_numeros_negativos():
    assert chamar([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_negativos_zero_e_positivos():
    assert chamar([-2, 0, 7, -8, 3], 3) == [7, 3, 0]


def test_valores_duplicados_sao_mantidos():
    assert chamar([5, 5, 3, 1], 2) == [5, 5]


def test_duplicados_no_meio_do_resultado():
    assert chamar([4, 2, 4, 9, 2], 4) == [9, 4, 4, 2]


def test_todos_elementos_iguais():
    assert chamar([7, 7, 7, 7], 3) == [7, 7, 7]


def test_lista_ja_ordenada_crescente():
    assert chamar([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert chamar([10, 8, 6, 4, 2], 2) == [10, 8]


def test_numeros_grandes():
    assert chamar([10**9, -10**9, 123456789, 0], 2) == [10**9, 123456789]


def test_tamanho_do_resultado_igual_a_k():
    lst = [9, 3, 7, 1, 5, 8, 2]
    for k in range(len(lst) + 1):
        assert len(chamar(lst, k)) == k


def test_resultado_esta_em_ordem_decrescente():
    resultado = chamar([12, 3, 45, 7, 23, 56, 1], 5)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]


def test_listas_aleatorias_comparadas_com_resultado_esperado():
    rng = random.Random(2024)
    for _ in range(50):
        n = rng.randint(1, 30)
        lst = [rng.randint(-50, 50) for _ in range(n)]
        k = rng.randint(0, n)
        esperado = sorted(lst, reverse=True)[:k]
        assert chamar(lst, k) == esperado


def test_nao_utiliza_sort_nem_sorted():
    try:
        fonte = inspect.getsource(inspect.getmodule(top_k))
    except (OSError, TypeError):
        pytest.skip("Codigo-fonte indisponivel para inspecao")
    arvore = ast.parse(fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Name):
            assert no.id != "sorted", "Uso de sorted nao e permitido"
        if isinstance(no, ast.Attribute):
            assert no.attr != "sort", "Uso de .sort nao e permitido"
            assert no.attr != "sorted", "Uso de sorted nao e permitido"
