import pytest
from codigo.alvo import sort_age


def test_sort_age_exemplo_do_enunciado():
    pessoas = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(pessoas) == [("M", 30), ("M", 23), ("F", 19)]


def test_sort_age_lista_vazia():
    assert sort_age([]) == []


def test_sort_age_um_elemento():
    assert sort_age([("F", 40)]) == [("F", 40)]


def test_sort_age_dois_elementos_fora_de_ordem():
    assert sort_age([("M", 10), ("F", 20)]) == [("F", 20), ("M", 10)]


def test_sort_age_dois_elementos_ja_ordenados():
    assert sort_age([("F", 20), ("M", 10)]) == [("F", 20), ("M", 10)]


def test_sort_age_lista_ja_ordenada_decrescente():
    pessoas = [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]
    assert sort_age(pessoas) == [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]


def test_sort_age_lista_em_ordem_crescente():
    pessoas = [("M", 1), ("F", 2), ("M", 3), ("F", 4), ("M", 5)]
    assert sort_age(pessoas) == [("M", 5), ("F", 4), ("M", 3), ("F", 2), ("M", 1)]


def test_sort_age_ordem_embaralhada():
    pessoas = [("F", 33), ("M", 12), ("F", 67), ("M", 45), ("F", 5), ("M", 21)]
    esperado = [("F", 67), ("M", 45), ("F", 33), ("M", 21), ("M", 12), ("F", 5)]
    assert sort_age(pessoas) == esperado


def test_sort_age_ordena_por_idade_e_nao_por_genero():
    pessoas = [("A", 10), ("Z", 50), ("M", 30)]
    assert sort_age(pessoas) == [("Z", 50), ("M", 30), ("A", 10)]


def test_sort_age_mesmo_genero_para_todos():
    pessoas = [("F", 25), ("F", 18), ("F", 60), ("F", 42)]
    assert sort_age(pessoas) == [("F", 60), ("F", 42), ("F", 25), ("F", 18)]


def test_sort_age_idade_zero():
    pessoas = [("M", 0), ("F", 3), ("M", 1)]
    assert sort_age(pessoas) == [("F", 3), ("M", 1), ("M", 0)]


def test_sort_age_idades_grandes():
    pessoas = [("M", 1000), ("F", 999999), ("M", 50000)]
    assert sort_age(pessoas) == [("F", 999999), ("M", 50000), ("M", 1000)]


def test_sort_age_idades_com_digitos_diferentes_ordem_numerica():
    pessoas = [("M", 9), ("F", 100), ("M", 20)]
    assert sort_age(pessoas) == [("F", 100), ("M", 20), ("M", 9)]


def test_sort_age_preserva_pares_genero_idade():
    pessoas = [("F", 19), ("M", 23), ("F", 30), ("M", 15)]
    resultado = sort_age(pessoas)
    assert sorted(resultado) == sorted([("F", 19), ("M", 23), ("F", 30), ("M", 15)])
    assert resultado == [("F", 30), ("M", 23), ("F", 19), ("M", 15)]


def test_sort_age_retorna_lista():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert isinstance(resultado, list)


def test_sort_age_mantem_tamanho():
    pessoas = [("M", i) for i in [5, 3, 8, 1, 9, 2]]
    resultado = sort_age(pessoas)
    assert len(resultado) == 6


def test_sort_age_lista_grande():
    idades = list(range(1, 101))
    pessoas = [("M" if i % 2 else "F", i) for i in [37, 2, 99, 54, 1] + [x for x in idades if x not in (37, 2, 99, 54, 1)]]
    resultado = sort_age(pessoas)
    esperado = sorted(pessoas, key=lambda p: p[1], reverse=True)
    assert resultado == esperado


def test_sort_age_idades_em_ordem_decrescente_exceto_ultimo():
    pessoas = [("M", 40), ("F", 30), ("M", 20), ("F", 50)]
    assert sort_age(pessoas) == [("F", 50), ("M", 40), ("F", 30), ("M", 20)]
