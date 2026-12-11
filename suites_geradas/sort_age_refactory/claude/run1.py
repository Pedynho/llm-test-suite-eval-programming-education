import pytest
from codigo.alvo import sort_age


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
    esperado = [("M", 90), ("F", 70), ("M", 50), ("F", 30), ("M", 10)]
    assert sort_age(list(pessoas)) == esperado


def test_lista_desordenada_varios_elementos():
    pessoas = [("F", 33), ("M", 5), ("F", 81), ("M", 47), ("F", 12), ("M", 64)]
    esperado = [("F", 81), ("M", 64), ("M", 47), ("F", 33), ("F", 12), ("M", 5)]
    assert sort_age(list(pessoas)) == esperado


def test_genero_permanece_associado_a_idade_correta():
    pessoas = [("F", 1), ("M", 2), ("F", 3), ("M", 4)]
    resultado = sort_age(list(pessoas))
    assert resultado == [("M", 4), ("F", 3), ("M", 2), ("F", 1)]


def test_todos_do_mesmo_genero():
    pessoas = [("M", 25), ("M", 18), ("M", 40), ("M", 33)]
    esperado = [("M", 40), ("M", 33), ("M", 25), ("M", 18)]
    assert sort_age(list(pessoas)) == esperado


def test_ordena_por_idade_e_nao_por_genero():
    pessoas = [("A", 1), ("Z", 100), ("M", 50)]
    esperado = [("Z", 100), ("M", 50), ("A", 1)]
    assert sort_age(list(pessoas)) == esperado


def test_idade_zero_e_idades_grandes():
    pessoas = [("F", 0), ("M", 120), ("F", 99), ("M", 1)]
    esperado = [("M", 120), ("F", 99), ("M", 1), ("F", 0)]
    assert sort_age(list(pessoas)) == esperado


def test_resultado_tem_mesmo_tamanho_e_mesmos_elementos():
    pessoas = [("F", 27), ("M", 61), ("F", 3), ("M", 45), ("F", 38)]
    resultado = sort_age(list(pessoas))
    assert len(resultado) == len(pessoas)
    assert sorted(resultado) == sorted(pessoas)


def test_resultado_e_uma_lista_de_tuplas():
    resultado = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert isinstance(resultado, list)
    assert all(isinstance(p, tuple) for p in resultado)


def test_maior_idade_no_inicio_e_menor_no_fim():
    pessoas = [("M", 15), ("F", 72), ("M", 8), ("F", 55), ("M", 31)]
    resultado = sort_age(list(pessoas))
    assert resultado[0] == ("F", 72)
    assert resultado[-1] == ("M", 8)


def test_lista_grande_ordenada_corretamente():
    pessoas = [("M" if i % 2 == 0 else "F", i) for i in range(1, 101)]
    pessoas_embaralhadas = pessoas[50:] + pessoas[:50]
    pessoas_embaralhadas = pessoas_embaralhadas[::3] + pessoas_embaralhadas[1::3] + pessoas_embaralhadas[2::3]
    esperado = sorted(pessoas, key=lambda p: p[1], reverse=True)
    assert sort_age(list(pessoas_embaralhadas)) == esperado


def test_idades_em_ordem_estritamente_decrescente_no_resultado():
    pessoas = [("F", 44), ("M", 2), ("F", 67), ("M", 19), ("F", 88), ("M", 53)]
    resultado = sort_age(list(pessoas))
    idades = [p[1] for p in resultado]
    for i in range(len(idades) - 1):
        assert idades[i] > idades[i + 1]
