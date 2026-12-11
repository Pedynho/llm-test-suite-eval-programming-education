from codigo.alvo import top_k

def test_ordem_decrescente():
    assert top_k([4, 9, 1], 3) == [9, 4, 1]

def test_um_elemento():
    assert top_k([7], 1) == [7]

def test_k_zero():
    assert top_k([1, 2, 3], 0) == []

def test_k_igual_tamanho():
    assert top_k([1, 2], 2) == [2, 1]

def test_tipo_de_retorno():
    assert isinstance(top_k([1], 1), list)
