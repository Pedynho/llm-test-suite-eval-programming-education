import ast
import inspect
import random

import pytest

import codigo.alvo as modulo_alvo
from codigo.alvo import top_k


def chamar(lst, k):
    return top_k(list(lst), k)


def test_exemplo_basico_retorna_maiores_em_ordem_decrescente():
    assert chamar([1, 5, 3, 9, 7], 3) == [9, 7, 5]


def test_retorna_lista():
    resultado = chamar([4, 2, 8], 2)
    assert isinstance(resultado, list)


def test_k_igual_a_um_retorna_maximo():
    assert chamar([3, 10, -2, 7], 1) == [10]


def test_k_zero_retorna_lista_vazia():
    assert chamar([3, 1, 2], 0) == []


def test_k_igual_ao_tamanho_retorna_lista_toda_decrescente():
    assert chamar([2, 9, 4, 1, 6], 5) == [9, 6, 4, 2, 1]


def test_lista_com_um_elemento():
    assert chamar([42], 1) == [42]


def test_numeros_negativos():
    assert chamar([-5, -1, -10, -3], 2) == [-1, -3]


def test_mistura_de_positivos_negativos_e_zero():
    assert chamar([0, -4, 7, -1, 3], 3) == [7, 3, 0]


def test_valores_duplicados_sao_mantidos():
    assert chamar([5, 1, 5, 3, 5], 3) == [5, 5, 5]


def test_duplicados_parcialmente_no_top_k():
    assert chamar([4, 8, 8, 2, 6], 3) == [8, 8, 6]


def test_todos_elementos_iguais():
    assert chamar([7, 7, 7, 7], 2) == [7, 7]


def test_lista_ja_ordenada_crescente():
    assert chamar([1, 2, 3, 4, 5, 6], 4) == [6, 5, 4, 3]


def test_lista_ja_ordenada_decrescente():
    assert chamar([10, 8, 6, 4, 2], 3) == [10, 8, 6]


def test_numeros_grandes():
    assert chamar([10**9, -10**9, 123456789, 999999999], 2) == [10**9, 999999999]


@pytest.mark.parametrize("semente", [0, 1, 2, 3, 4])
def test_listas_aleatorias_comparadas_com_resultado_esperado(semente):
    rng = random.Random(semente)
    lst = [rng.randint(-100, 100) for _ in range(30)]
    k = rng.randint(0, len(lst))
    copia = list(lst)
    esperado = []
    for _ in range(k):
        m = max(copia)
        esperado.append(m)
        copia.remove(m)
    assert chamar(lst, k) == esperado


def test_tamanho_do_resultado_igual_a_k():
    lst = [3, 1, 4, 1, 5, 9, 2, 6]
    for k in range(len(lst) + 1):
        assert len(chamar(lst, k)) == k


def _obter_arvore_do_modulo():
    try:
        fonte = inspect.getsource(modulo_alvo)
    except (OSError, TypeError):
        pytest.skip("Nao foi possivel obter o codigo-fonte do modulo")
    return ast.parse(fonte)


def test_nao_usa_funcao_sorted():
    arvore = _obter_arvore_do_modulo()
    for no in ast.walk(arvore):
        if isinstance(no, ast.Name) and no.id == "sorted":
            pytest.fail("Uso de sorted nao e permitido")


def test_nao_usa_metodo_sort():
    arvore = _obter_arvore_do_modulo()
    for no in ast.walk(arvore):
        if isinstance(no, ast.Attribute) and no.attr == "sort":
            pytest.fail("Uso de .sort nao e permitido")
