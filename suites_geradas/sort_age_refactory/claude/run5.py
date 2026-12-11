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


def test_lista_com_dois_elementos_fora_de_ordem():
    assert sort_age([("M", 10), ("F", 20)]) == [("F", 20), ("M", 10)]


def test_lista_com_dois_elementos_ja_ordenados():
    assert sort_age([("F", 20), ("M", 10)]) == [("F", 20), ("M", 10)]


def test_lista_ja_ordenada_decrescente_permanece_igual():
    pessoas = [("M", 50), ("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    esperado = [("M", 50), ("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(list(pessoas)) == esperado


def test_lista_em_ordem_crescente_e_invertida():
    pessoas = [("M", 10), ("F", 20), ("M", 30), ("F", 40), ("M", 50)]
    esperado = [("M", 50), ("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(pessoas) == esperado


def test_ordena_pela_idade_e_nao_pelo_genero():
    pessoas = [("F", 5), ("M", 99), ("F", 50), ("M", 1)]
    esperado = [("M", 99), ("F", 50), ("F", 5), ("M", 1)]
    assert sort_age(pessoas) == esperado


def test_mantem_genero_associado_a_idade():
    pessoas = [("F", 33), ("M", 77), ("F", 12), ("M", 45)]
    resultado = sort_age(pessoas)
    assert ("M", 77) in resultado
    assert ("F", 33) in resultado
    assert ("F", 12) in resultado
    assert ("M", 45) in resultado
    assert resultado == [("M", 77), ("M", 45), ("F", 33), ("F", 12)]


def test_todos_do_mesmo_genero():
    pessoas = [("M", 3), ("M", 18), ("M", 7), ("M", 65)]
    assert sort_age(pessoas) == [("M", 65), ("M", 18), ("M", 7), ("M", 3)]


def test_idade_zero_fica_no_final():
    pessoas = [("F", 0), ("M", 2), ("F", 1)]
    assert sort_age(pessoas) == [("M", 2), ("F", 1), ("F", 0)]


def test_retorna_uma_lista():
    resultado = sort_age([("M", 23), ("F", 19)])
    assert isinstance(resultado, list)


def test_elementos_retornados_sao_tuplas():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert all(isinstance(p, tuple) for p in resultado)


def test_tamanho_da_lista_preservado():
    pessoas = [("M", 23), ("F", 19), ("M", 30), ("F", 55), ("M", 8)]
    assert len(sort_age(list(pessoas))) == 5


def test_lista_grande_embaralhada():
    rng = random.Random(12345)
    idades = rng.sample(range(1, 200), 60)
    pessoas = [(rng.choice(["M", "F"]), idade) for idade in idades]
    esperado = sorted(pessoas, key=lambda p: p[1], reverse=True)
    assert sort_age(list(pessoas)) == esperado


@pytest.mark.parametrize(
    "pessoas, esperado",
    [
        ([("F", 1), ("M", 2), ("F", 3)], [("F", 3), ("M", 2), ("F", 1)]),
        ([("M", 100), ("F", 1), ("M", 50)], [("M", 100), ("M", 50), ("F", 1)]),
        ([("F", 21), ("F", 22)], [("F", 22), ("F", 21)]),
        ([("M", 44), ("F", 11), ("M", 33), ("F", 22)], [("M", 44), ("M", 33), ("F", 22), ("F", 11)]),
    ],
)
def test_varios_casos_parametrizados(pessoas, esperado):
    assert sort_age(pessoas) == esperado


def test_maior_idade_no_inicio_e_menor_no_final():
    pessoas = [("F", 47), ("M", 12), ("F", 88), ("M", 3), ("F", 60)]
    resultado = sort_age(pessoas)
    assert resultado[0] == ("F", 88)
    assert resultado[-1] == ("M", 3)


def test_resultado_em_ordem_estritamente_decrescente_de_idade():
    pessoas = [("M", 15), ("F", 72), ("M", 39), ("F", 4), ("M", 58), ("F", 27)]
    resultado = sort_age(pessoas)
    idades = [p[1] for p in resultado]
    assert all(idades[i] > idades[i + 1] for i in range(len(idades) - 1))
