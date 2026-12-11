import ast
import inspect
import textwrap

import pytest

from codigo.alvo import top_k


def _call(lst, k):
    return top_k(list(lst), k)


def test_exemplo_basico_retorna_maiores_em_ordem_decrescente():
    assert _call([1, 5, 3, 9, 2], 3) == [9, 5, 3]


def test_k_igual_a_um_retorna_lista_com_maximo():
    assert _call([4, 8, 1, 7], 1) == [8]


def test_k_zero_retorna_lista_vazia():
    assert _call([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_inteira_decrescente():
    assert _call([3, 1, 4, 2, 5], 5) == [5, 4, 3, 2, 1]


def test_retorno_e_do_tipo_lista():
    resultado = _call([10, 20, 30], 2)
    assert isinstance(resultado, list)


def test_tamanho_do_resultado_igual_a_k():
    resultado = _call([7, 3, 9, 1, 5, 8], 4)
    assert len(resultado) == 4


def test_lista_com_um_elemento():
    assert _call([42], 1) == [42]


def test_valores_duplicados_sao_mantidos():
    assert _call([5, 1, 5, 3, 5], 3) == [5, 5, 5]


def test_duplicados_parcialmente_incluidos():
    assert _call([2, 7, 7, 1, 4], 3) == [7, 7, 4]


def test_numeros_negativos():
    assert _call([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_negativos_positivos_e_zero():
    assert _call([-2, 0, 3, -7, 5, 1], 4) == [5, 3, 1, 0]


def test_lista_ja_ordenada_crescente():
    assert _call([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert _call([9, 8, 7, 6, 5], 2) == [9, 8]


def test_todos_elementos_iguais():
    assert _call([4, 4, 4, 4], 3) == [4, 4, 4]


def test_numeros_grandes():
    assert _call([10**9, 3, 10**12, -10**15, 7], 2) == [10**12, 10**9]


def test_lista_maior_com_k_intermediario():
    dados = [15, 3, 27, 8, 42, 16, 4, 23, 11, 35, 1, 19]
    assert _call(dados, 5) == [42, 35, 27, 23, 19]


def test_resultado_esta_em_ordem_decrescente():
    dados = [12, 45, 2, 41, 45, 0, -3, 18, 33]
    resultado = _call(dados, 6)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]


def test_resultado_contem_exatamente_os_maiores_valores():
    dados = [6, 2, 9, 2, 8, 1, 9, 3]
    resultado = _call(dados, 4)
    assert resultado == [9, 9, 8, 6]


def test_maior_elemento_no_final_da_lista():
    assert _call([1, 2, 3, 100], 1) == [100]


def test_maior_elemento_no_inicio_da_lista():
    assert _call([100, 2, 3, 1], 2) == [100, 3]


def test_nao_usa_sort_nem_sorted():
    fonte = textwrap.dedent(inspect.getsource(top_k))
    arvore = ast.parse(fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call):
            func = no.func
            if isinstance(func, ast.Name):
                assert func.id != "sorted", "Uso de sorted() nao e permitido"
            if isinstance(func, ast.Attribute):
                assert func.attr != "sort", "Uso de .sort() nao e permitido"
