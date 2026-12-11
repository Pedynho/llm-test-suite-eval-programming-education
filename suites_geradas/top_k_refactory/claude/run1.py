import ast
import inspect
import builtins

import pytest

from codigo.alvo import top_k


def test_exemplo_basico_k_tres():
    assert top_k([1, 5, 3, 9, 7], 3) == [9, 7, 5]


def test_k_igual_a_um_retorna_maior_elemento():
    assert top_k([4, 2, 8, 6], 1) == [8]


def test_k_zero_retorna_lista_vazia():
    assert top_k([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_da_lista_retorna_todos_ordenados_decrescente():
    assert top_k([3, 1, 4, 2, 5], 5) == [5, 4, 3, 2, 1]


def test_lista_com_um_elemento():
    assert top_k([42], 1) == [42]


def test_numeros_negativos():
    assert top_k([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_positivos_e_negativos():
    assert top_k([-2, 7, 0, -8, 3], 3) == [7, 3, 0]


def test_valores_duplicados_sao_mantidos():
    assert top_k([5, 1, 5, 3, 5], 2) == [5, 5]


def test_duplicados_misturados_com_outros_valores():
    assert top_k([2, 9, 4, 9, 4, 1], 4) == [9, 9, 4, 4]


def test_todos_elementos_iguais():
    assert top_k([7, 7, 7, 7], 3) == [7, 7, 7]


def test_lista_ja_ordenada_crescente():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert top_k([6, 5, 4, 3, 2, 1], 3) == [6, 5, 4]


def test_lista_com_zeros():
    assert top_k([0, 0, 1, 0], 2) == [1, 0]


def test_numeros_grandes():
    assert top_k([10**9, 5, 10**12, -10**15], 2) == [10**12, 10**9]


def test_retorna_lista():
    resultado = top_k([3, 1, 2], 2)
    assert isinstance(resultado, list)


def test_tamanho_do_resultado_igual_a_k():
    resultado = top_k(list(range(20)), 7)
    assert len(resultado) == 7


def test_lista_grande_comparada_com_referencia():
    dados = [(i * 37) % 101 - 50 for i in range(100)]
    esperado = list(reversed(__import__("heapq").nsmallest(len(dados), dados)))[:10]
    assert top_k(list(dados), 10) == esperado


def test_resultado_em_ordem_decrescente():
    resultado = top_k([12, 3, 45, 7, 23, 8, 19], 5)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]
    assert resultado == [45, 23, 19, 12, 8]


def test_nao_usa_sorted_em_tempo_de_execucao(monkeypatch):
    def proibido(*args, **kwargs):
        raise AssertionError("Uso de sorted nao permitido")

    monkeypatch.setattr(builtins, "sorted", proibido)
    assert top_k([4, 9, 1, 6], 2) == [9, 6]


def test_codigo_fonte_nao_usa_sort_nem_sorted():
    fonte = inspect.getsource(top_k)
    arvore = ast.parse(inspect.cleandoc(fonte) if fonte.startswith((" ", "\t")) else fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call):
            if isinstance(no.func, ast.Name):
                assert no.func.id != "sorted", "Uso de sorted nao permitido"
            if isinstance(no.func, ast.Attribute):
                assert no.func.attr != "sort", "Uso de .sort nao permitido"
