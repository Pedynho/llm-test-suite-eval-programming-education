from codigo.alvo import sort_age

def test_oficial_001():
    assert sort_age([("F", 19)]) == [('F', 19)]

def test_oficial_002():
    assert sort_age([("M", 35), ("F", 18), ("M", 23), ("F", 19), ("M", 30), ("M", 17)]) == [('M', 35), ('M', 30), ('M', 23), ('F', 19), ('F', 18), ('M', 17)]

def test_oficial_003():
    assert sort_age([("F", 18), ("M", 23), ("F", 19), ("M", 30), ("M", 17)]) == [('M', 30), ('M', 23), ('F', 19), ('F', 18), ('M', 17)]

def test_oficial_004():
    assert sort_age([("F", 18), ("M", 23), ("F", 19), ("M", 30)]) == [('M', 30), ('M', 23), ('F', 19), ('F', 18)]

def test_oficial_005():
    assert sort_age([("M", 23), ("F", 19), ("M", 30)]) == [('M', 30), ('M', 23), ('F', 19)]

def test_oficial_006():
    assert sort_age([]) == []
