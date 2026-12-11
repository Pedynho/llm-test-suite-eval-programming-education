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


def test_ordenacao_usa_idade_e_nao_genero():
    pessoas = [("A", 1), ("Z", 2), ("B", 3)]
    assert sort_age(list(pessoas)) == [("B", 3), ("Z", 2), ("A", 1)]


def test_mais_velho_no_inicio_e_mais_novo_no_fim():
    pessoas = [("F", 33), ("M", 81), ("F", 5), ("M", 47), ("F", 19)]
    resultado = sort_age(list(pessoas))
    assert resultado[0] == ("M", 81)
    assert resultado[-1] == ("F", 5)


def test_tuplas_sao_mantidas_intactas():
    pessoas = [("F", 33), ("M", 81), ("F", 5), ("M", 47)]
    resultado = sort_age(list(pessoas))
    assert sorted(resultado) == sorted(pessoas)
    assert len(resultado) == len(pessoas)


def test_retorna_uma_lista():
    resultado = sort_age([("M", 23), ("F", 19)])
    assert isinstance(resultado, list)


def test_idades_com_zero_e_valores_grandes():
    pessoas = [("M", 0), ("F", 120), ("M", 1), ("F", 99)]
    assert sort_age(list(pessoas)) == [("F", 120), ("F", 99), ("M", 1), ("M", 0)]


def test_mesmo_genero_para_todos():
    pessoas = [("F", 25), ("F", 60), ("F", 18), ("F", 44)]
    assert sort_age(list(pessoas)) == [("F", 60), ("F", 44), ("F", 25), ("F", 18)]


def test_lista_media_embaralhada():
    pessoas = [
        ("M", 23), ("F", 19), ("M", 30), ("F", 55), ("M", 41),
        ("F", 8), ("M", 67), ("F", 12), ("M", 35), ("F", 72),
    ]
    assert sort_age(list(pessoas)) == _esperado(pessoas)


@pytest.mark.parametrize("semente", [1, 7, 42, 123, 2024])
def test_listas_aleatorias_com_idades_unicas(semente):
    rng = random.Random(semente)
    idades = rng.sample(range(0, 150), 30)
    pessoas = [(rng.choice(["M", "F"]), idade) for idade in idades]
    assert sort_age(list(pessoas)) == _esperado(pessoas)
