from codigo.alvo import top_k

def test_caso_tipico():
    assert top_k([10, 2, 7], 2) == [10, 7]

def test_k_maior():
    assert top_k([3, 8], 9) == [8, 3]

def test_k_zero():
    assert top_k([5], 0) == []

def test_vazia():
    assert top_k([], 1) == []

def test_duplicados():
    assert top_k([2, 2, 2], 2) == [2, 2]

def test_negativos_na_lista():
    assert top_k([-5, -1, -9], 2) == [-1, -5]
