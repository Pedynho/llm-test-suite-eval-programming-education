import ast
import builtins
import inspect
import random
import textwrap

import pytest

from codigo.alvo import top_k


def _esperado(lst, k):
    return sorted(lst, reverse=True)[:k]


def test_exemplo_basico_retorna_maiores_em_ordem_decrescente():
    assert top_k([1, 5, 3, 9, 7], 3) == [9, 7, 5]


def test_k_igual_a_um_retorna_apenas_o_maior():
    assert top_k([4, 2, 8, 6], 1) == [8]


def test_k_igual_ao_tamanho_retorna_lista_toda_ordenada_decrescente():
    assert top_k([3, 1, 2], 3) == [3, 2, 1]


def test_k_zero_retorna_lista_vazia():
    assert top_k([3, 1, 2], 0) == []


def test_retorno_e_do_tipo_lista():
    resultado = top_k([10, 20, 30], 2)
    assert isinstance(resultado, list)


def test_tamanho_do_retorno_igual_a_k():
    resultado = top_k([5, 9, 1, 3, 7, 2], 4)
    assert len(resultado) == 4


def test_lista_com_valores_duplicados_mantem_repeticoes():
    assert top_k([5, 5, 3, 5, 1], 3) == [5, 5, 5]


def test_duplicados_parciais_no_topo():
    assert top_k([4, 9, 9, 2, 7], 3) == [9, 9, 7]


def test_lista_com_numeros_negativos():
    assert top_k([-5, -1, -10, -3], 2) == [-1, -3]


def test_lista_com_negativos_e_positivos_misturados():
    assert top_k([-2, 0, 3, -7, 8, 1], 4) == [8, 3, 1, 0]


def test_lista_com_um_unico_elemento():
    assert top_k([42], 1) == [42]


def test_lista_ja_ordenada_crescente():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_lista_ja_ordenada_decrescente():
    assert top_k([6, 5, 4, 3, 2, 1], 3) == [6, 5, 4]


def test_todos_elementos_iguais():
    assert top_k([7, 7, 7, 7], 2) == [7, 7]


def test_lista_com_zeros():
    assert top_k([0, 0, 0, 1], 2) == [1, 0]


def test_numeros_grandes():
    assert top_k([10**9, 10**12, 5, 10**15], 2) == [10**15, 10**12]


def test_resultado_em_ordem_decrescente_nao_crescente():
    resultado = top_k([3, 8, 1, 9, 4], 3)
    assert resultado == [9, 8, 4]
    assert resultado != [4, 8, 9]


@pytest.mark.parametrize("semente", range(10))
def test_listas_aleatorias_comparadas_com_resultado_esperado(semente):
    rng = random.Random(semente)
    tamanho = rng.randint(1, 30)
    lst = [rng.randint(-100, 100) for _ in range(tamanho)]
    k = rng.randint(0, tamanho)
    esperado = _esperado(list(lst), k)
    assert top_k(list(lst), k) == esperado


@pytest.mark.parametrize(
    "lst, k, esperado",
    [
        ([2, 1], 1, [2]),
        ([1, 2], 2, [2, 1]),
        ([10, -10, 0], 2, [10, 0]),
        ([3, 3, 2, 2, 1, 1], 4, [3, 3, 2, 2]),
        ([100, 50, 75, 25], 4, [100, 75, 50, 25]),
    ],
)
def test_casos_parametrizados_variados(lst, k, esperado):
    assert top_k(list(lst), k) == esperado


def test_nao_utiliza_builtin_sorted_em_tempo_de_execucao(monkeypatch):
    def sorted_proibido(*args, **kwargs):
        raise AssertionError("Uso de sorted() nao e permitido")

    monkeypatch.setattr(builtins, "sorted", sorted_proibido)
    assert top_k([4, 1, 7, 3], 2) == [7, 4]


def test_codigo_fonte_nao_usa_sort_nem_sorted():
    try:
        fonte = inspect.getsource(top_k)
    except (OSError, TypeError):
        pytest.skip("Nao foi possivel obter o codigo-fonte da funcao")
    arvore = ast.parse(textwrap.dedent(fonte))
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call):
            func = no.func
            if isinstance(func, ast.Name) and func.id == "sorted":
                pytest.fail("Uso de sorted() nao e permitido")
            if isinstance(func, ast.Attribute) and func.attr == "sort":
                pytest.fail("Uso de .sort() nao e permitido")
