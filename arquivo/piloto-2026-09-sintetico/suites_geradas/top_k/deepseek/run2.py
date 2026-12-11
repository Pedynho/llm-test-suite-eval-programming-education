from codigo.alvo import top_k

def test_basico():
    assert top_k([1, 5, 3], 2) == [5, 3]

def test_maior_primeiro():
    assert top_k([8, 2], 1) == [8]

def test_k_zero():
    assert top_k([4], 0) == []
