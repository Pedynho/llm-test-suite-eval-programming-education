import ast
import builtins
import inspect
import random

import pytest

from codigo.alvo import top_k


def _esperado(lst, k):
    copia = list(lst)
    resultado = []
    for _ in range(k):
        m = max(copia)
        resultado.append(m)
        copia.remove(m)
    return resultado


def test_exemplo_basico_retorna_maiores_em_ordem_decrescente():
    assert top_k([1, 5, 3, 9, 2], 3) == [9, 5, 3]


def test_retorno_e_uma_lista():
    resultado = top_k([4, 1, 7], 2)
    assert isinstance(resultado, list)


def test_k_igual_a_um_retorna_apenas_o_maximo():
    assert top_k([3, 8, 1, 6], 1) == [8]


def test_k_zero_retorna_lista_vazia():
    assert top_k([3, 8, 1, 6], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_inteira_decrescente():
    assert top_k([4, 2, 9, 1, 7], 5) == [9, 7, 4, 2, 1]


def test_tamanho_do_resultado_igual_a_k():
    resultado = top_k([10, 20, 30, 40, 50, 60], 4)
    assert len(resultado) == 4


def test_lista_com_um_unico_elemento():
    assert top_k([42], 1) == [42]


def test_lista_ja_ordenada_crescente():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert top_k([9, 8, 7, 6, 5], 2) == [9, 8]


def test_numeros_negativos():
    assert top_k([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_positivos_negativos_e_zero():
    assert top_k([-2, 0, 5, -7, 3], 3) == [5, 3, 0]


def test_valores_duplicados_sao_mantidos():
    assert top_k([5, 1, 5, 3, 5], 3) == [5, 5, 5]


def test_duplicados_parcialmente_no_top_k():
    assert top_k([4, 4, 2, 9, 2], 4) == [9, 4, 4, 2]


def test_todos_elementos_iguais():
    assert top_k([7, 7, 7, 7], 2) == [7, 7]


def test_numeros_grandes():
    assert top_k([10**9, -10**9, 10**12, 0], 2) == [10**12, 10**9]


def test_resultado_esta_em_ordem_decrescente():
    resultado = top_k([12, 3, 45, 7, 23, 1, 88, 15], 5)
    assert all(resultado[i] >= resultado[i + 1] for i in range(len(resultado) - 1))


@pytest.mark.parametrize("semente", [0, 1, 2, 3, 4, 5, 6, 7])
def test_listas_aleatorias_comparadas_com_resultado_esperado(semente):
    rng = random.Random(semente)
    n = rng.randint(1, 30)
    lst = [rng.randint(-50, 50) for _ in range(n)]
    k = rng.randint(0, n)
    esperado = _esperado(lst, k)
    assert top_k(list(lst), k) == esperado


def test_nao_usa_sorted_em_tempo_de_execucao(monkeypatch):
    def proibido(*args, **kwargs):
        raise AssertionError("uso de sorted nao permitido")

    monkeypatch.setattr(builtins, "sorted", proibido)
    assert top_k([3, 1, 4, 1, 5, 9, 2, 6], 3) == [9, 6, 5]


def test_codigo_fonte_nao_usa_sort_nem_sorted():
    try:
        fonte = inspect.getsource(top_k)
    except (OSError, TypeError):
        pytest.skip("codigo fonte indisponivel")
    arvore = ast.parse(fonte.lstrip() if not fonte.startswith(" ") else "if True:\n" + fonte)
    for no in ast.walk(arvore):
        if isinstance(no, ast.Name) and no.id == "sorted":
            pytest.fail("uso de sorted nao permitido")
        if isinstance(no, ast.Attribute) and no.attr == "sort":
            pytest.fail("uso de .sort nao permitido")
