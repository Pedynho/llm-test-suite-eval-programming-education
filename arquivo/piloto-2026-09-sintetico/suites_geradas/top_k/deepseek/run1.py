from codigo.alvo import top_k

def test_simples():
    assert top_k([1, 5, 3], 2) == [5, 3]

def test_k_zero():
    assert top_k([1, 2], 0) == []

def test_todos():
    assert top_k([3, 1, 2], 3) == [3, 2, 1]

def test_vazia():
    assert top_k([], 2) == []
