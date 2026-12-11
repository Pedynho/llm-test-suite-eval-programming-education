from codigo.alvo import top_k

def test_dois_maiores():
    assert top_k([1, 5, 3], 2) == [5, 3]

def test_k_excede():
    assert top_k([2, 1], 4) == [2, 1]

def test_k_zero():
    assert top_k([9], 0) == []

def test_k_negativo():
    assert top_k([9, 1], -2) == []

def test_lista_vazia():
    assert top_k([], 5) == []

def test_duplicados():
    assert top_k([4, 4, 1], 2) == [4, 4]

def test_um_elemento():
    assert top_k([6], 1) == [6]
