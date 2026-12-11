import ast
import builtins
import inspect
import random

import pytest

import codigo.alvo as modulo_alvo
from codigo.alvo import top_k


def chamar(lst, k):
    return top_k(list(lst), k)


def esperado(lst, k):
    copia = list(lst)
    resultado = []
    for _ in range(k):
        m = max(copia)
        resultado.append(m)
        copia.remove(m)
    return resultado


def test_exemplo_basico_retorna_tres_maiores_em_ordem_decrescente():
    assert chamar([1, 5, 3, 9, 7], 3) == [9, 7, 5]


def test_k_igual_a_um_retorna_lista_com_o_maior_elemento():
    assert chamar([4, 2, 8, 6], 1) == [8]


def test_k_igual_a_zero_retorna_lista_vazia():
    assert chamar([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_toda_em_ordem_decrescente():
    assert chamar([3, 1, 4, 1, 5, 9, 2, 6], 8) == [9, 6, 5, 4, 3, 2, 1, 1]


def test_lista_com_um_unico_elemento():
    assert chamar([42], 1) == [42]


def test_valores_duplicados_sao_mantidos_no_resultado():
    assert chamar([5, 5, 3, 5, 1], 3) == [5, 5, 5]


def test_duplicados_parcialmente_incluidos():
    assert chamar([2, 7, 7, 1, 4], 3) == [7, 7, 4]


def test_todos_elementos_iguais():
    assert chamar([3, 3, 3, 3], 2) == [3, 3]


def test_numeros_negativos():
    assert chamar([-5, -1, -3, -10, -2], 3) == [-1, -2, -3]


def test_mistura_de_negativos_positivos_e_zero():
    assert chamar([0, -4, 7, -1, 3, 0], 4) == [7, 3, 0, 0]


def test_lista_ja_ordenada_crescente():
    assert chamar([1, 2, 3, 4, 5, 6], 4) == [6, 5, 4, 3]


def test_lista_ja_ordenada_decrescente():
    assert chamar([10, 8, 6, 4, 2], 2) == [10, 8]


def test_numeros_grandes():
    assert chamar([10**9, -10**9, 10**12, 5], 2) == [10**12, 10**9]


def test_retorno_e_uma_lista():
    resultado = chamar([3, 1, 2], 2)
    assert isinstance(resultado, list)


def test_tamanho_do_resultado_igual_a_k():
    resultado = chamar([9, 2, 5, 7, 1, 8], 4)
    assert len(resultado) == 4


def test_resultado_esta_em_ordem_decrescente():
    resultado = chamar([12, 45, 3, 67, 23, 89, 1], 5)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]


def test_listas_aleatorias_comparadas_com_resultado_esperado():
    rng = random.Random(12345)
    for _ in range(50):
        n = rng.randint(1, 30)
        lst = [rng.randint(-50, 50) for _ in range(n)]
        k = rng.randint(0, n)
        assert chamar(lst, k) == esperado(lst, k)


def test_nao_utiliza_funcao_sorted_em_tempo_de_execucao(monkeypatch):
    def proibido(*args, **kwargs):
        raise AssertionError("Uso de sorted nao e permitido")

    monkeypatch.setattr(builtins, "sorted", proibido)
    assert chamar([4, 9, 1, 7, 3], 3) == [9, 7, 4]


def test_codigo_fonte_nao_usa_sort_nem_sorted():
    fonte = inspect.getsource(modulo_alvo)
    arvore = ast.parse(fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Name) and no.id == "sorted":
            pytest.fail("Uso de sorted nao e permitido")
        if isinstance(no, ast.Attribute) and no.attr == "sort":
            pytest.fail("Uso de .sort nao e permitido")
