import builtins
import inspect
import random

import pytest

from codigo.alvo import top_k


def test_top_k_exemplo_basico_k3():
    assert top_k([1, 5, 3, 9, 7], 3) == [9, 7, 5]


def test_top_k_k_igual_a_um_retorna_maior_elemento():
    assert top_k([4, 2, 8, 6], 1) == [8]


def test_top_k_k_zero_retorna_lista_vazia():
    assert top_k([3, 1, 2], 0) == []


def test_top_k_k_igual_ao_tamanho_retorna_lista_ordenada_decrescente():
    assert top_k([3, 1, 4, 2], 4) == [4, 3, 2, 1]


def test_top_k_lista_com_um_elemento():
    assert top_k([42], 1) == [42]


def test_top_k_com_numeros_negativos():
    assert top_k([-5, -1, -10, -3], 2) == [-1, -3]


def test_top_k_com_negativos_e_positivos_misturados():
    assert top_k([-2, 0, 7, -8, 3], 3) == [7, 3, 0]


def test_top_k_com_valores_duplicados_inclui_repeticoes():
    assert top_k([5, 1, 5, 3, 5], 2) == [5, 5]


def test_top_k_duplicados_parcialmente_selecionados():
    assert top_k([4, 4, 2, 9, 9, 1], 3) == [9, 9, 4]


def test_top_k_todos_elementos_iguais():
    assert top_k([7, 7, 7, 7], 3) == [7, 7, 7]


def test_top_k_lista_ja_ordenada_crescente():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_top_k_lista_ja_ordenada_decrescente():
    assert top_k([10, 8, 6, 4, 2], 2) == [10, 8]


def test_top_k_retorna_lista():
    resultado = top_k([3, 1, 2], 2)
    assert isinstance(resultado, list)


def test_top_k_tamanho_do_resultado_igual_a_k():
    resultado = top_k([9, 3, 5, 1, 7, 2], 4)
    assert len(resultado) == 4


def test_top_k_resultado_em_ordem_decrescente():
    resultado = top_k([12, 4, 19, 3, 8, 15, 1], 5)
    for i in range(len(resultado) - 1):
        assert resultado[i] >= resultado[i + 1]


def test_top_k_com_zeros():
    assert top_k([0, 0, -1, 0], 2) == [0, 0]


def test_top_k_numeros_grandes():
    assert top_k([10**9, 5, 10**12, -10**10], 2) == [10**12, 10**9]


def test_top_k_listas_aleatorias_comparado_com_esperado():
    rng = random.Random(12345)
    for _ in range(50):
        tamanho = rng.randint(1, 30)
        lst = [rng.randint(-100, 100) for _ in range(tamanho)]
        k = rng.randint(0, tamanho)
        esperado = sorted(lst, reverse=True)[:k]
        assert top_k(list(lst), k) == esperado


def test_top_k_nao_usa_sorted(monkeypatch):
    def sorted_proibido(*args, **kwargs):
        raise AssertionError("Uso de sorted nao permitido")

    monkeypatch.setattr(builtins, "sorted", sorted_proibido)
    assert top_k([3, 9, 1, 7], 2) == [9, 7]


def test_top_k_nao_usa_sort_nem_sorted_no_codigo_fonte():
    try:
        fonte = inspect.getsource(top_k)
    except (OSError, TypeError):
        pytest.skip("Codigo fonte indisponivel")
    assert ".sort(" not in fonte
    assert "sorted(" not in fonte
