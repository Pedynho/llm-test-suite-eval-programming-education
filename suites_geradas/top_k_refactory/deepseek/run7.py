import pytest
from codigo.alvo import top_k


def test_top_k_retorna_maior_valor_quando_k_um():
    assert top_k([3, 1, 4, 1, 5, 9, 2, 6], 1) == [9]


def test_top_k_retorna_tres_maiores_em_ordem_decrescente():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_top_k_com_k_igual_ao_tamanho_da_lista():
    assert top_k([5, 1, 4, 2, 3], 5) == [5, 4, 3, 2, 1]


def test_top_k_lista_ja_ordenada_decrescente():
    assert top_k([9, 7, 5, 3, 1], 2) == [9, 7]


def test_top_k_lista_ja_ordenada_crescente():
    assert top_k([1, 3, 5, 7, 9], 3) == [9, 7, 5]


def test_top_k_com_valores_negativos():
    assert top_k([-5, -1, -3, -2, -4], 2) == [-1, -2]


def test_top_k_com_valores_repetidos():
    assert top_k([4, 4, 2, 4, 1], 3) == [4, 4, 4]


def test_top_k_lista_com_um_elemento():
    assert top_k([42], 1) == [42]


def test_top_k_com_valores_misturados_positivos_e_negativos():
    assert top_k([-3, 0, 5, -1, 2, -4, 8], 4) == [8, 5, 2, 0]


def test_top_k_nao_altera_ordem_esperada_com_k_zero():
    assert top_k([1, 2, 3], 0) == []
