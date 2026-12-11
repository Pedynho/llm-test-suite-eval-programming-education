import random

import pytest

from codigo.alvo import sort_age


def _esperado(lst):
    return sorted(lst, key=lambda p: p[1], reverse=True)


def test_exemplo_do_enunciado():
    pessoas = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(list(pessoas)) == [("M", 30), ("M", 23), ("F", 19)]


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
    assert sort_age(list(pessoas)) == [
        ("M", 90),
        ("F", 70),
        ("M", 50),
        ("F", 30),
        ("M", 10),
    ]


def test_ordena_por_idade_e_nao_por_genero():
    pessoas = [("F", 5), ("M", 1), ("F", 3), ("M", 4), ("F", 2)]
    assert sort_age(list(pessoas)) == [
        ("F", 5),
        ("M", 4),
        ("F", 3),
        ("F", 2),
        ("M", 1),
    ]


def test_genero_acompanha_a_idade_correspondente():
    pessoas = [("F", 25), ("M", 60), ("F", 40)]
    resultado = sort_age(list(pessoas))
    assert resultado == [("M", 60), ("F", 40), ("F", 25)]


def test_todos_do_mesmo_genero():
    pessoas = [("M", 33), ("M", 12), ("M", 78), ("M", 45)]
    assert sort_age(list(pessoas)) == [("M", 78), ("M", 45), ("M", 33), ("M", 12)]


def test_idade_zero_e_idades_grandes():
    pessoas = [("F", 0), ("M", 120), ("F", 1), ("M", 99)]
    assert sort_age(list(pessoas)) == [("M", 120), ("M", 99), ("F", 1), ("F", 0)]


def test_resultado_contem_os_mesmos_elementos():
    pessoas = [("M", 23), ("F", 19), ("M", 30), ("F", 45), ("M", 8)]
    resultado = sort_age(list(pessoas))
    assert len(resultado) == len(pessoas)
    assert sorted(resultado) == sorted(pessoas)


def test_retorna_uma_lista():
    resultado = sort_age([("M", 23), ("F", 19)])
    assert isinstance(resultado, list)


def test_elementos_retornados_sao_tuplas():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    for item in resultado:
        assert isinstance(item, tuple)


@pytest.mark.parametrize("semente", [1, 2, 3, 4, 5])
def test_listas_aleatorias(semente):
    rng = random.Random(semente)
    n = rng.randint(2, 30)
    idades = rng.sample(range(0, 150), n)
    pessoas = [(rng.choice(["M", "F"]), idade) for idade in idades]
    esperado = _esperado(pessoas)
    assert sort_age(list(pessoas)) == esperado


def test_lista_grande():
    rng = random.Random(123)
    idades = rng.sample(range(0, 1000), 200)
    pessoas = [(rng.choice(["M", "F"]), idade) for idade in idades]
    esperado = _esperado(pessoas)
    assert sort_age(list(pessoas)) == esperado
