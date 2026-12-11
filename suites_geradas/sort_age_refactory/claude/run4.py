import random

import pytest

from codigo.alvo import sort_age


def _esperado(pessoas):
    return sorted(pessoas, key=lambda p: p[1], reverse=True)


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


def test_genero_permanece_associado_a_idade_correta():
    pessoas = [("F", 5), ("M", 60), ("F", 33), ("M", 1), ("F", 99)]
    resultado = sort_age(list(pessoas))
    assert resultado == [("F", 99), ("M", 60), ("F", 33), ("F", 5), ("M", 1)]


def test_ordena_por_idade_e_nao_por_genero():
    pessoas = [("A", 1), ("Z", 2), ("M", 3)]
    assert sort_age(list(pessoas)) == [("M", 3), ("Z", 2), ("A", 1)]


def test_todos_do_mesmo_genero():
    pessoas = [("M", 15), ("M", 45), ("M", 25), ("M", 35)]
    assert sort_age(list(pessoas)) == [("M", 45), ("M", 35), ("M", 25), ("M", 15)]


def test_idade_zero_incluida():
    pessoas = [("F", 0), ("M", 12), ("F", 3)]
    assert sort_age(list(pessoas)) == [("M", 12), ("F", 3), ("F", 0)]


def test_idades_com_varios_digitos():
    pessoas = [("M", 9), ("F", 100), ("M", 10), ("F", 99)]
    assert sort_age(list(pessoas)) == [("F", 100), ("F", 99), ("M", 10), ("M", 9)]


def test_retorna_uma_lista():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert isinstance(resultado, list)


def test_elementos_retornados_sao_tuplas():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert all(isinstance(p, tuple) for p in resultado)


def test_mantem_mesma_quantidade_de_elementos():
    pessoas = [("M", 23), ("F", 19), ("M", 30), ("F", 41), ("M", 2)]
    resultado = sort_age(list(pessoas))
    assert len(resultado) == len(pessoas)
    assert sorted(resultado) == sorted(pessoas)


@pytest.mark.parametrize("semente", [0, 1, 2, 3, 4])
def test_lista_aleatoria_grande(semente):
    rnd = random.Random(semente)
    idades = rnd.sample(range(0, 500), 60)
    pessoas = [(rnd.choice(["M", "F"]), idade) for idade in idades]
    assert sort_age(list(pessoas)) == _esperado(pessoas)


@pytest.mark.parametrize(
    "pessoas",
    [
        [("F", 18), ("M", 81)],
        [("M", 40), ("F", 41), ("M", 39)],
        [("F", 7), ("F", 3), ("M", 5), ("M", 1), ("F", 9)],
        [("M", 22), ("F", 11), ("M", 33), ("F", 44), ("M", 55), ("F", 66)],
    ],
)
def test_casos_diversos_parametrizados(pessoas):
    assert sort_age(list(pessoas)) == _esperado(pessoas)


def test_resultado_em_ordem_estritamente_decrescente_de_idade():
    pessoas = [("M", 17), ("F", 64), ("M", 38), ("F", 2), ("M", 51), ("F", 29)]
    resultado = sort_age(list(pessoas))
    idades = [p[1] for p in resultado]
    assert all(idades[i] > idades[i + 1] for i in range(len(idades) - 1))
