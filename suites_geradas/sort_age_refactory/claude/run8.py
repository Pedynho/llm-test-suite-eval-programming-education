import random

import pytest

from codigo.alvo import sort_age


def _esperado(lst):
    return sorted(lst, key=lambda p: p[1], reverse=True)


def test_exemplo_do_enunciado():
    pessoas = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(pessoas) == [("M", 30), ("M", 23), ("F", 19)]


def test_lista_vazia_retorna_lista_vazia():
    assert sort_age([]) == []


def test_lista_com_um_elemento():
    assert sort_age([("F", 42)]) == [("F", 42)]


def test_dois_elementos_ja_ordenados():
    assert sort_age([("M", 50), ("F", 20)]) == [("M", 50), ("F", 20)]


def test_dois_elementos_fora_de_ordem():
    assert sort_age([("F", 20), ("M", 50)]) == [("M", 50), ("F", 20)]


def test_lista_ja_ordenada_decrescente_permanece_igual():
    pessoas = [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]
    assert sort_age(list(pessoas)) == pessoas


def test_lista_em_ordem_crescente_e_invertida():
    pessoas = [("M", 10), ("F", 30), ("M", 50), ("F", 70), ("M", 90)]
    assert sort_age(pessoas) == [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]


def test_ordenacao_considera_idade_e_nao_genero():
    pessoas = [("A", 5), ("Z", 40), ("M", 18), ("F", 33)]
    assert sort_age(pessoas) == [("Z", 40), ("F", 33), ("M", 18), ("A", 5)]


def test_genero_permanece_associado_a_idade_correta():
    pessoas = [("F", 25), ("M", 60), ("F", 45), ("M", 12)]
    resultado = sort_age(pessoas)
    assert resultado == [("M", 60), ("F", 45), ("F", 25), ("M", 12)]
    assert all(isinstance(p, tuple) and len(p) == 2 for p in resultado)


def test_todos_do_mesmo_genero():
    pessoas = [("F", 3), ("F", 99), ("F", 47), ("F", 1)]
    assert sort_age(pessoas) == [("F", 99), ("F", 47), ("F", 3), ("F", 1)]


def test_idade_zero_incluida():
    pessoas = [("M", 0), ("F", 1), ("M", 2)]
    assert sort_age(pessoas) == [("M", 2), ("F", 1), ("M", 0)]


def test_maior_idade_no_meio():
    pessoas = [("M", 20), ("F", 80), ("M", 40)]
    assert sort_age(pessoas) == [("F", 80), ("M", 40), ("M", 20)]


def test_retorna_lista():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert isinstance(resultado, list)


def test_resultado_contem_os_mesmos_elementos():
    pessoas = [("M", 23), ("F", 19), ("M", 30), ("F", 55), ("M", 7)]
    copia = list(pessoas)
    resultado = sort_age(pessoas)
    assert len(resultado) == len(copia)
    assert sorted(resultado) == sorted(copia)


@pytest.mark.parametrize("semente", [1, 2, 3, 4, 5])
def test_listas_aleatorias(semente):
    rng = random.Random(semente)
    idades = rng.sample(range(0, 120), 30)
    pessoas = [(rng.choice(["M", "F"]), idade) for idade in idades]
    esperado = _esperado(pessoas)
    assert sort_age(list(pessoas)) == esperado


def test_lista_grande_ordenada_corretamente():
    rng = random.Random(42)
    idades = rng.sample(range(0, 1000), 200)
    pessoas = [(rng.choice(["M", "F"]), idade) for idade in idades]
    esperado = _esperado(pessoas)
    resultado = sort_age(list(pessoas))
    assert resultado == esperado
    assert all(resultado[i][1] > resultado[i + 1][1] for i in range(len(resultado) - 1))
