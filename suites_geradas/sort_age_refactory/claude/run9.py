import pytest
from codigo.alvo import sort_age


def test_exemplo_do_enunciado():
    entrada = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(entrada) == [("M", 30), ("M", 23), ("F", 19)]


def test_lista_vazia_retorna_lista_vazia():
    assert sort_age([]) == []


def test_lista_com_um_elemento():
    assert sort_age([("F", 42)]) == [("F", 42)]


def test_dois_elementos_ja_ordenados():
    assert sort_age([("M", 50), ("F", 20)]) == [("M", 50), ("F", 20)]


def test_dois_elementos_fora_de_ordem():
    assert sort_age([("F", 20), ("M", 50)]) == [("M", 50), ("F", 20)]


def test_lista_ja_ordenada_decrescente_permanece_igual():
    entrada = [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]
    assert sort_age(entrada) == [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]


def test_lista_em_ordem_crescente_e_invertida():
    entrada = [("F", 1), ("M", 2), ("F", 3), ("M", 4), ("F", 5)]
    assert sort_age(entrada) == [("F", 5), ("M", 4), ("F", 3), ("M", 2), ("F", 1)]


def test_lista_embaralhada_maior():
    entrada = [("M", 33), ("F", 12), ("F", 87), ("M", 45), ("F", 5), ("M", 61), ("F", 29)]
    esperado = [("F", 87), ("M", 61), ("M", 45), ("M", 33), ("F", 29), ("F", 12), ("F", 5)]
    assert sort_age(entrada) == esperado


def test_ordena_por_idade_e_nao_por_genero():
    entrada = [("A", 10), ("Z", 5), ("M", 20), ("F", 15)]
    assert sort_age(entrada) == [("M", 20), ("F", 15), ("A", 10), ("Z", 5)]


def test_todos_do_mesmo_genero():
    entrada = [("F", 25), ("F", 40), ("F", 18), ("F", 33)]
    assert sort_age(entrada) == [("F", 40), ("F", 33), ("F", 25), ("F", 18)]


def test_genero_e_idade_permanecem_associados():
    entrada = [("F", 30), ("M", 60), ("F", 45)]
    resultado = sort_age(entrada)
    assert ("M", 60) in resultado
    assert ("F", 45) in resultado
    assert ("F", 30) in resultado
    assert resultado == [("M", 60), ("F", 45), ("F", 30)]


def test_idade_zero_e_idades_grandes():
    entrada = [("M", 0), ("F", 100), ("M", 1), ("F", 99)]
    assert sort_age(entrada) == [("F", 100), ("F", 99), ("M", 1), ("M", 0)]


def test_retorna_uma_lista():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert isinstance(resultado, list)


def test_elementos_retornados_sao_tuplas():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert all(isinstance(p, tuple) for p in resultado)


def test_tamanho_preservado():
    entrada = [("M", 23), ("F", 19), ("M", 30), ("F", 55), ("M", 8)]
    resultado = sort_age(list(entrada))
    assert len(resultado) == 5


def test_mesmos_elementos_preservados():
    entrada = [("M", 23), ("F", 19), ("M", 30), ("F", 55), ("M", 8)]
    resultado = sort_age(list(entrada))
    assert sorted(resultado) == sorted(entrada)


def test_maior_idade_no_inicio_e_menor_no_fim():
    entrada = [("F", 44), ("M", 3), ("F", 77), ("M", 21)]
    resultado = sort_age(entrada)
    assert resultado[0] == ("F", 77)
    assert resultado[-1] == ("M", 3)


def test_resultado_estritamente_decrescente_em_idade():
    entrada = [("M", 13), ("F", 72), ("M", 38), ("F", 9), ("M", 54), ("F", 27), ("M", 66)]
    resultado = sort_age(entrada)
    idades = [p[1] for p in resultado]
    assert all(idades[i] > idades[i + 1] for i in range(len(idades) - 1))


def test_lista_grande_comparada_com_sorted():
    entrada = [("M" if i % 2 == 0 else "F", (i * 37) % 101) for i in range(101)]
    esperado = sorted(entrada, key=lambda p: p[1], reverse=True)
    assert sort_age(list(entrada)) == esperado


def test_maior_idade_no_meio_da_lista():
    entrada = [("M", 10), ("F", 20), ("M", 99), ("F", 15), ("M", 5)]
    assert sort_age(entrada) == [("M", 99), ("F", 20), ("F", 15), ("M", 10), ("M", 5)]
