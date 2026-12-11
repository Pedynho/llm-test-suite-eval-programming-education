import pytest
from codigo.alvo import sort_age


def test_single_person():
    assert sort_age([("M", 25)]) == [("M", 25)]


def test_example_from_statement():
    assert sort_age([("M", 23), ("F", 19), ("M", 30)]) == [
        ("M", 30),
        ("M", 23),
        ("F", 19),
    ]


def test_already_sorted_descending():
    lst = [("M", 40), ("F", 35), ("M", 20)]
    assert sort_age(lst) == [("M", 40), ("F", 35), ("M", 20)]


def test_already_sorted_ascending():
    lst = [("F", 18), ("M", 22), ("F", 30)]
    assert sort_age(lst) == [("F", 30), ("M", 22), ("F", 18)]


def test_two_people():
    assert sort_age([("F", 20), ("M", 25)]) == [("M", 25), ("F", 20)]


def test_many_people():
    lst = [("M", 23), ("F", 19), ("M", 30), ("F", 45), ("M", 12), ("F", 60)]
    expected = [("F", 60), ("F", 45), ("M", 30), ("M", 23), ("F", 19), ("M", 12)]
    assert sort_age(lst) == expected


def test_returns_list():
    result = sort_age([("M", 23), ("F", 19)])
    assert isinstance(result, list)


def test_all_females():
    lst = [("F", 10), ("F", 30), ("F", 20)]
    assert sort_age(lst) == [("F", 30), ("F", 20), ("F", 10)]


def test_all_males():
    lst = [("M", 10), ("M", 30), ("M", 20)]
    assert sort_age(lst) == [("M", 30), ("M", 20), ("M", 10)]


def test_preserves_tuples():
    result = sort_age([("M", 23), ("F", 19), ("M", 30)])
    for person in result:
        assert isinstance(person, tuple)
        assert len(person) == 2
        assert isinstance(person[0], str)
        assert isinstance(person[1], int)
