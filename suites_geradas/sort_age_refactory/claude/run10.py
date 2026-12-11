import random

import pytest

from codigo.alvo import sort_age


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
    assert sort_age([("M", 20), ("F", 50)]) == [("F", 50), ("M", 20)]


def test_lista_ja_ordenada_decrescente_permanece_igual():
    pessoas = [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]
    assert sort_age(pessoas) == [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]


def test_lista_em_ordem_crescente_e_invertida():
    pessoas = [("F", 1), ("M", 2), ("F", 3), ("M", 4), ("F", 5)]
    assert sort_age(pessoas) == [("F", 5), ("M", 4), ("F", 3), ("M", 2), ("F", 1)]


def test_ordena_pela_idade_e_nao_pelo_genero():
    pessoas = [("A", 10), ("Z", 30), ("M", 20)]
    assert sort_age(pessoas) == [("Z", 30), ("M", 20), ("A", 10)]


def test_genero_nao_influencia_ordenacao_mesmo_genero():
    pessoas = [("F", 33), ("F", 11), ("F", 22), ("F", 44)]
    assert sort_age(pessoas) == [("F", 44), ("F", 33), ("F", 22), ("F", 11)]


def test_tuplas_mantem_genero_associado_a_idade():
    pessoas = [("M", 15), ("F", 60), ("M", 45), ("F", 5)]
    resultado = sort_age(pessoas)
    assert resultado == [("F", 60), ("M", 45), ("M", 15), ("F", 5)]
    assert set(resultado) == {("M", 15), ("F", 60), ("M", 45), ("F", 5)}


def test_idades_com_diferentes_quantidades_de_digitos():
    pessoas = [("M", 9), ("F", 100), ("M", 25), ("F", 3)]
    assert sort_age(pessoas) == [("F", 100), ("M", 25), ("M", 9), ("F", 3)]


def test_idade_zero():
    pessoas = [("M", 0), ("F", 1), ("M", 2)]
    assert sort_age(pessoas) == [("M", 2), ("F", 1), ("M", 0)]


def test_maior_idade_no_meio():
    pessoas = [("M", 10), ("F", 99), ("M", 20)]
    assert sort_age(pessoas) == [("F", 99), ("M", 20), ("M", 10)]


def test_retorna_uma_lista():
    resultado = sort_age([("M", 23), ("F", 19)])
    assert isinstance(resultado, list)


def test_tamanho_do_resultado_igual_ao_da_entrada():
    pessoas = [("M", 23), ("F", 19), ("M", 30), ("F", 41), ("M", 7)]
    resultado = sort_age(list(pessoas))
    assert len(resultado) == len(pessoas)


def test_resultado_contem_mesmos_elementos_da_entrada():
    pessoas = [("M", 23), ("F", 19), ("M", 30), ("F", 41), ("M", 7)]
    resultado = sort_age(list(pessoas))
    assert sorted(resultado) == sorted(pessoas)


@pytest.mark.parametrize("semente", [1, 2, 3, 4, 5])
def test_lista_aleatoria_grande(semente):
    rng = random.Random(semente)
    idades = rng.sample(range(0, 500), 50)
    pessoas = [(rng.choice(["M", "F"]), idade) for idade in idades]
    esperado = sorted(pessoas, key=lambda p: p[1], reverse=True)
    assert sort_age(list(pessoas)) == esperado


def test_idades_em_ordem_alternada():
    pessoas = [("M", 1), ("F", 10), ("M", 2), ("F", 9), ("M", 3), ("F", 8)]
    assert sort_age(pessoas) == [
        ("F", 10), ("F", 9), ("F", 8), ("M", 3), ("M", 2), ("M", 1)
    ]
