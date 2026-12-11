import ast
import inspect
import random

import pytest

import codigo.alvo as modulo_alvo
from codigo.alvo import top_k


def _chamar(lst, k):
    return top_k(list(lst), k)


def _esperado(lst, k):
    copia = list(lst)
    resultado = []
    for _ in range(k):
        m = max(copia)
        resultado.append(m)
        copia.remove(m)
    return resultado


def test_exemplo_basico_retorna_tres_maiores_em_ordem_decrescente():
    assert _chamar([1, 5, 3, 9, 7], 3) == [9, 7, 5]


def test_retorna_uma_lista():
    resultado = _chamar([4, 2, 8], 2)
    assert isinstance(resultado, list)


def test_k_igual_a_um_retorna_apenas_o_maior():
    assert _chamar([3, 10, 2, 8], 1) == [10]


def test_k_zero_retorna_lista_vazia():
    assert _chamar([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_toda_em_ordem_decrescente():
    assert _chamar([4, 1, 3, 2, 5], 5) == [5, 4, 3, 2, 1]


def test_lista_com_um_elemento_e_k_um():
    assert _chamar([42], 1) == [42]


def test_lista_ja_ordenada_crescente():
    assert _chamar([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert _chamar([9, 8, 7, 6, 5], 2) == [9, 8]


def test_valores_duplicados_entre_os_maiores_sao_mantidos():
    assert _chamar([5, 3, 5, 1], 2) == [5, 5]


def test_valores_duplicados_com_k_maior_que_quantidade_de_repeticoes():
    assert _chamar([2, 7, 7, 4, 7, 1], 4) == [7, 7, 7, 4]


def test_todos_elementos_iguais():
    assert _chamar([3, 3, 3, 3], 3) == [3, 3, 3]


def test_numeros_negativos():
    assert _chamar([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_positivos_negativos_e_zero():
    assert _chamar([-2, 0, 4, -7, 3, 0], 4) == [4, 3, 0, 0]


def test_numeros_grandes():
    assert _chamar([10**9, 5, 10**12, -10**12, 7], 3) == [10**12, 10**9, 7]


def test_tamanho_do_resultado_e_igual_a_k():
    lst = [8, 3, 6, 1, 9, 2, 7]
    for k in range(len(lst) + 1):
        assert len(_chamar(lst, k)) == k


def test_resultado_esta_em_ordem_decrescente():
    resultado = _chamar([12, 4, 19, 7, 3, 15, 11], 5)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]


def test_listas_aleatorias_comparadas_com_resultado_esperado():
    gerador = random.Random(12345)
    for _ in range(50):
        tamanho = gerador.randint(1, 30)
        lst = [gerador.randint(-100, 100) for _ in range(tamanho)]
        k = gerador.randint(0, tamanho)
        assert _chamar(lst, k) == _esperado(lst, k)


def test_nao_utiliza_sort_nem_sorted():
    try:
        fonte = inspect.getsource(modulo_alvo)
    except (OSError, TypeError):
        pytest.skip("Nao foi possivel obter o codigo-fonte da submissao")
    arvore = ast.parse(fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Name) and no.id == "sorted":
            pytest.fail("Uso proibido de sorted")
        if isinstance(no, ast.Attribute) and no.attr == "sort":
            pytest.fail("Uso proibido de .sort")
