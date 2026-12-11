import ast
import inspect
import random

import pytest

import codigo.alvo as modulo_alvo
from codigo.alvo import top_k


def _esperado(lst, k):
    return sorted(lst, reverse=True)[:k]


def test_exemplo_basico_retorna_maiores_em_ordem_decrescente():
    assert top_k([1, 5, 3, 9, 2], 3) == [9, 5, 3]


def test_retorno_e_uma_lista():
    resultado = top_k([4, 1, 7], 2)
    assert isinstance(resultado, list)


def test_k_igual_a_um_retorna_apenas_o_maior():
    assert top_k([10, 40, 30, 20], 1) == [40]


def test_k_zero_retorna_lista_vazia():
    assert top_k([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_inteira_ordenada_decrescente():
    assert top_k([3, 1, 4, 1, 5, 9, 2, 6], 8) == [9, 6, 5, 4, 3, 2, 1, 1]


def test_lista_com_um_elemento():
    assert top_k([42], 1) == [42]


def test_lista_ja_ordenada_crescente():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert top_k([6, 5, 4, 3, 2, 1], 4) == [6, 5, 4, 3]


def test_valores_duplicados_sao_mantidos():
    assert top_k([5, 1, 5, 3, 5], 3) == [5, 5, 5]


def test_duplicados_parciais_no_topo():
    assert top_k([7, 7, 2, 9, 9, 1], 4) == [9, 9, 7, 7]


def test_todos_elementos_iguais():
    assert top_k([4, 4, 4, 4], 2) == [4, 4]


def test_numeros_negativos():
    assert top_k([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_negativos_zero_e_positivos():
    assert top_k([-2, 0, 3, -7, 8, 0], 4) == [8, 3, 0, 0]


def test_numeros_grandes():
    assert top_k([10**9, -10**9, 123456789, 0], 2) == [10**9, 123456789]


@pytest.mark.parametrize("semente", [0, 1, 2, 3, 4, 5, 6, 7])
def test_listas_aleatorias_comparadas_com_resultado_esperado(semente):
    rng = random.Random(semente)
    tamanho = rng.randint(1, 50)
    lst = [rng.randint(-100, 100) for _ in range(tamanho)]
    k = rng.randint(0, tamanho)
    assert top_k(list(lst), k) == _esperado(lst, k)


def test_resultado_tem_exatamente_k_elementos():
    lst = [9, 3, 8, 1, 7, 2, 6]
    for k in range(len(lst) + 1):
        assert len(top_k(list(lst), k)) == k


def test_nao_utiliza_sorted_nem_sort():
    fonte = inspect.getsource(modulo_alvo)
    arvore = ast.parse(fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call):
            func = no.func
            if isinstance(func, ast.Name):
                assert func.id != "sorted", "Uso de sorted() nao e permitido"
            if isinstance(func, ast.Attribute):
                assert func.attr != "sort", "Uso de .sort() nao e permitido"
        if isinstance(no, ast.Name):
            assert no.id != "sorted", "Uso de sorted nao e permitido"
