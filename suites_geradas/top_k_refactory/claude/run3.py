import ast
import builtins
import inspect

import pytest

import codigo.alvo as alvo_modulo
from codigo.alvo import top_k


def _chamar(lst, k):
    return top_k(list(lst), k)


def test_exemplo_basico_retorna_maiores_em_ordem_decrescente():
    assert _chamar([1, 5, 3, 9, 2], 3) == [9, 5, 3]


def test_k_igual_a_um_retorna_apenas_o_maximo():
    assert _chamar([4, 8, 1, 7], 1) == [8]


def test_k_zero_retorna_lista_vazia():
    assert _chamar([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_inteira_ordenada_decrescente():
    assert _chamar([3, 1, 4, 1, 5, 9, 2, 6], 8) == [9, 6, 5, 4, 3, 2, 1, 1]


def test_lista_com_um_elemento():
    assert _chamar([42], 1) == [42]


def test_valores_duplicados_no_topo_sao_mantidos():
    assert _chamar([5, 5, 3, 1], 2) == [5, 5]


def test_todos_valores_iguais():
    assert _chamar([7, 7, 7, 7], 3) == [7, 7, 7]


def test_numeros_negativos():
    assert _chamar([-10, -3, -7, -1, -20], 2) == [-1, -3]


def test_mistura_de_negativos_positivos_e_zero():
    assert _chamar([0, -5, 3, -2, 8, 0], 4) == [8, 3, 0, 0]


def test_lista_ja_em_ordem_crescente():
    assert _chamar([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_em_ordem_decrescente():
    assert _chamar([10, 9, 8, 7, 6], 2) == [10, 9]


def test_maior_elemento_no_final_da_lista():
    assert _chamar([2, 1, 3, 100], 2) == [100, 3]


def test_numeros_grandes():
    assert _chamar([10**9, 5, 10**12, -10**15, 7], 3) == [10**12, 10**9, 7]


def test_retorno_e_do_tipo_lista():
    resultado = _chamar([3, 1, 2], 2)
    assert isinstance(resultado, list)


def test_tamanho_do_retorno_igual_a_k():
    lst = [9, 4, 6, 2, 8, 1, 7]
    for k in range(len(lst) + 1):
        assert len(_chamar(lst, k)) == k


def test_resultado_esta_em_ordem_decrescente():
    resultado = _chamar([12, 3, 45, 7, 19, 3, 0, -4, 22], 6)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]


def test_lista_maior_varios_valores_de_k():
    lst = [15, 3, 27, 8, 27, -1, 0, 42, 11, 8, 5]
    esperado_completo = [42, 27, 27, 15, 11, 8, 8, 5, 3, 0, -1]
    for k in range(len(lst) + 1):
        assert _chamar(lst, k) == esperado_completo[:k]


def test_nao_usa_sorted_em_tempo_de_execucao(monkeypatch):
    def sorted_proibido(*args, **kwargs):
        raise AssertionError("Uso de sorted nao permitido")

    monkeypatch.setattr(builtins, "sorted", sorted_proibido)
    assert _chamar([4, 2, 9, 1], 2) == [9, 4]


def test_codigo_fonte_nao_usa_sort_nem_sorted():
    fonte = inspect.getsource(alvo_modulo)
    arvore = ast.parse(fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call):
            func = no.func
            if isinstance(func, ast.Name):
                assert func.id != "sorted", "Uso de sorted nao permitido"
            if isinstance(func, ast.Attribute):
                assert func.attr != "sort", "Uso de .sort nao permitido"
        if isinstance(no, ast.Name):
            assert no.id != "sorted", "Referencia a sorted nao permitida"
        if isinstance(no, ast.Attribute):
            assert no.attr != "sort", "Referencia a .sort nao permitida"
