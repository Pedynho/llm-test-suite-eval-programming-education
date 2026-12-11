from codigo.alvo import top_k

def test_dois_maiores():
    assert top_k([1, 5, 3], 2) == [5, 3]

def test_k_excede_tamanho():
    assert top_k([2, 1], 5) == [2, 1]

def test_k_zero_retorna_vazio():
    assert top_k([1, 2], 0) == []

def test_k_negativo_retorna_vazio():
    assert top_k([1, 2], -3) == []

def test_lista_vazia():
    assert top_k([], 3) == []

def test_preserva_duplicados():
    assert top_k([4, 4, 1], 2) == [4, 4]

def test_nao_modifica_entrada():
    original = [1, 9, 5]
    top_k(original, 2)
    assert original == [1, 9, 5]

def test_retorna_lista():
    assert isinstance(top_k([3, 1], 1), list)
