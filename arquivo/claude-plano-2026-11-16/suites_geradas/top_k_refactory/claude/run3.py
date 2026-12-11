import ast
import inspect
import random

import pytest

import codigo.alvo as alvo_mod
from codigo.alvo import top_k


def _esperado(lst, k):
    copia = list(lst)
    resultado = []
    for _ in range(k):
        m = max(copia)
        resultado.append(m)
        copia.remove(m)
    return resultado


def test_exemplo_basico_retorna_tres_maiores():
    assert top_k([1, 5, 3, 9, 2, 8], 3) == [9, 8, 5]


def test_retorno_e_lista():
    resultado = top_k([4, 2, 7], 2)
    assert isinstance(resultado, list)


def test_k_igual_a_um_retorna_maximo():
    assert top_k([3, 10, 7, 1], 1) == [10]


def test_k_zero_retorna_lista_vazia():
    assert top_k([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_inteira_decrescente():
    assert top_k([4, 1, 3, 2], 4) == [4, 3, 2, 1]


def test_lista_com_um_elemento():
    assert top_k([42], 1) == [42]


def test_tamanho_do_resultado_igual_a_k():
    lst = [5, 9, 1, 3, 7, 2, 8]
    for k in range(len(lst) + 1):
        assert len(top_k(list(lst), k)) == k


def test_valores_duplicados_sao_mantidos():
    assert top_k([5, 5, 3, 5, 1], 3) == [5, 5, 5]


def test_duplicados_parcialmente_incluidos():
    assert top_k([2, 7, 7, 4, 1], 3) == [7, 7, 4]


def test_todos_elementos_iguais():
    assert top_k([3, 3, 3, 3], 2) == [3, 3]


def test_numeros_negativos():
    assert top_k([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_positivos_negativos_e_zero():
    assert top_k([0, -2, 4, -7, 3, 1], 4) == [4, 3, 1, 0]


def test_lista_ja_ordenada_crescente():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert top_k([9, 8, 7, 6, 5], 2) == [9, 8]


def test_numeros_grandes():
    assert top_k([10**9, 5, 10**12, -10**15, 7], 2) == [10**12, 10**9]


def test_resultado_em_ordem_decrescente():
    lst = [12, 4, 19, 33, 1, 8, 25, 16]
    resultado = top_k(list(lst), 5)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]


def test_listas_aleatorias_comparadas_com_esperado():
    rng = random.Random(2024)
    for _ in range(50):
        n = rng.randint(1, 30)
        lst = [rng.randint(-100, 100) for _ in range(n)]
        k = rng.randint(0, n)
        assert top_k(list(lst), k) == _esperado(lst, k)


def test_listas_aleatorias_com_muitos_duplicados():
    rng = random.Random(7)
    for _ in range(30):
        n = rng.randint(1, 20)
        lst = [rng.randint(0, 3) for _ in range(n)]
        k = rng.randint(0, n)
        assert top_k(list(lst), k) == _esperado(lst, k)


def test_nao_usa_sorted_nem_sort():
    try:
        fonte = inspect.getsource(alvo_mod)
    except (OSError, TypeError):
        pytest.skip("Codigo-fonte indisponivel")
    arvore = ast.parse(fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call):
            func = no.func
            if isinstance(func, ast.Name) and func.id == "sorted":
                pytest.fail("Uso proibido de sorted()")
            if isinstance(func, ast.Attribute) and func.attr == "sort":
                pytest.fail("Uso proibido de .sort()")
        if isinstance(no, ast.Name) and no.id == "sorted":
            pytest.fail("Referencia proibida a sorted")
