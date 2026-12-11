import pytest
from codigo.alvo import sort_age


def test_sort_age_exemplo_do_enunciado():
    pessoas = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(pessoas) == [("M", 30), ("M", 23), ("F", 19)]


def test_sort_age_lista_vazia():
    assert sort_age([]) == []


def test_sort_age_um_elemento():
    assert sort_age([("F", 42)]) == [("F", 42)]


def test_sort_age_dois_elementos_fora_de_ordem():
    assert sort_age([("M", 10), ("F", 20)]) == [("F", 20), ("M", 10)]


def test_sort_age_dois_elementos_ja_ordenados():
    assert sort_age([("F", 20), ("M", 10)]) == [("F", 20), ("M", 10)]


def test_sort_age_lista_ja_ordenada_decrescente():
    pessoas = [("M", 50), ("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    esperado = [("M", 50), ("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(pessoas) == esperado


def test_sort_age_lista_em_ordem_crescente():
    pessoas = [("M", 10), ("F", 20), ("M", 30), ("F", 40), ("M", 50)]
    esperado = [("M", 50), ("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(pessoas) == esperado


def test_sort_age_ordem_aleatoria():
    pessoas = [("F", 33), ("M", 5), ("F", 71), ("M", 18), ("F", 47), ("M", 2)]
    esperado = [("F", 71), ("F", 47), ("F", 33), ("M", 18), ("M", 5), ("M", 2)]
    assert sort_age(pessoas) == esperado


def test_sort_age_ordena_pela_idade_nao_pelo_genero():
    pessoas = [("A", 1), ("Z", 2), ("M", 3)]
    assert sort_age(pessoas) == [("M", 3), ("Z", 2), ("A", 1)]


def test_sort_age_todos_mesmo_genero():
    pessoas = [("F", 25), ("F", 60), ("F", 15), ("F", 38)]
    esperado = [("F", 60), ("F", 38), ("F", 25), ("F", 15)]
    assert sort_age(pessoas) == esperado


def test_sort_age_preserva_par_genero_idade():
    pessoas = [("M", 23), ("F", 19), ("M", 30), ("F", 27)]
    resultado = sort_age(pessoas)
    assert sorted(resultado) == sorted([("M", 23), ("F", 19), ("M", 30), ("F", 27)])
    assert ("F", 27) in resultado
    assert ("M", 27) not in resultado


def test_sort_age_tamanho_preservado():
    pessoas = [("M", i) for i in range(20)]
    resultado = sort_age(list(pessoas))
    assert len(resultado) == 20


def test_sort_age_lista_grande():
    idades = [17, 89, 3, 45, 62, 28, 91, 54, 10, 76, 33, 1, 68]
    pessoas = [("M" if i % 2 == 0 else "F", idade) for i, idade in enumerate(idades)]
    resultado = sort_age(list(pessoas))
    esperado = sorted(pessoas, key=lambda p: p[1], reverse=True)
    assert resultado == esperado


def test_sort_age_idades_com_zero():
    pessoas = [("M", 0), ("F", 5), ("M", 2)]
    assert sort_age(pessoas) == [("F", 5), ("M", 2), ("M", 0)]


def test_sort_age_retorna_lista():
    resultado = sort_age([("M", 23), ("F", 19)])
    assert isinstance(resultado, list)


def test_sort_age_elementos_sao_tuplas():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    for item in resultado:
        assert isinstance(item, tuple)
        assert len(item) == 2


def test_sort_age_idades_estritamente_decrescentes():
    pessoas = [("F", 12), ("M", 99), ("F", 56), ("M", 34), ("F", 78)]
    resultado = sort_age(pessoas)
    idades = [p[1] for p in resultado]
    for a, b in zip(idades, idades[1:]):
        assert a > b
