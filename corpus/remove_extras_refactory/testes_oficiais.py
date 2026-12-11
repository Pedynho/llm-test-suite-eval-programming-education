from codigo.alvo import remove_extras

def test_oficial_001():
    assert remove_extras([1, 1, 1, 2, 3]) == [1, 2, 3]

def test_oficial_002():
    assert remove_extras([1, 5, 1, 1, 3, 2]) == [1, 5, 3, 2]

def test_oficial_003():
    assert remove_extras([]) == []

def test_oficial_004():
    assert remove_extras([3, 4, 5, 1, 3]) == [3, 4, 5, 1]

def test_oficial_005():
    assert remove_extras([3, 4, 5, 1, 3]) == [3, 4, 5, 1]

def test_oficial_006():
    assert remove_extras([3, 4, 5, 1, 3]) == [3, 4, 5, 1]
