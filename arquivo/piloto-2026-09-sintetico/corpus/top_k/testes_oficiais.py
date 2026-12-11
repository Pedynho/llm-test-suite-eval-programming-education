from codigo.alvo import top_k

def test_of_basico():
    assert top_k([1, 5, 3], 2) == [5, 3]

def test_of_k_maior_que_lista():
    assert top_k([2, 1], 5) == [2, 1]

def test_of_k_zero():
    assert top_k([1, 2], 0) == []

def test_of_k_negativo():
    assert top_k([1, 2], -1) == []

def test_of_vazia():
    assert top_k([], 3) == []

def test_of_duplicados():
    assert top_k([4, 4, 1], 2) == [4, 4]

def test_of_nao_modifica_entrada():
    original = [1, 9, 5]
    copia = list(original)
    top_k(original, 2)
    assert original == copia

def test_of_tipo_lista():
    assert isinstance(top_k([1, 2, 3], 2), list)
