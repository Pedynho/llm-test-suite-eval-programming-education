import pytest
from codigo.alvo import sort_age


def test_single_person():
    assert sort_age([("M", 25)]) == [("M", 25)]


def test_already_sorted_descending():
    lst = [("M", 30), ("F", 25), ("M", 20)]
    assert sort_age(lst) == [("M", 30), ("F", 25), ("M", 20)]


def test_ascending_order():
    lst = [("F", 19), ("M", 23), ("M", 30)]
    assert sort_age(lst) == [("M", 30), ("M", 23), ("F", 19)]


def test_unsorted_mixed():
    lst = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(lst) == [("M", 30), ("M", 23), ("F", 19)]


def test_example_from_statement():
    lst = [("M", 23), ("F", 19), ("M", 30)]
    result = sort_age(lst)
    assert result == [("M", 30), ("M", 23), ("F", 19)]


def test_two_people():
    assert sort_age([("F", 40), ("M", 20)]) == [("F", 40), ("M", 20)]
    assert sort_age([("F", 20), ("M", 40)]) == [("M", 40), ("F", 20)]


def test_many_people():
    lst = [("F", 15), ("M", 50), ("F", 35), ("M", 22), ("F", 41)]
    expected = [("M", 50), ("F", 41), ("F", 35), ("M", 22), ("F", 15)]
    assert sort_age(lst) == expected


def test_returns_list():
    result = sort_age([("M", 23), ("F", 19)])
    assert isinstance(result, list)


def test_same_gender():
    lst = [("M", 18), ("M", 60), ("M", 30), ("M", 45)]
    expected = [("M", 60), ("M", 45), ("M", 30), ("M", 18)]
    assert sort_age(lst) == expected


def test_all_females():
    lst = [("F", 22), ("F", 55), ("F", 33), ("F", 41)]
    expected = [("F", 55), ("F", 41), ("F", 33), ("F", 22)]
    assert sort_age(lst) == expected


def test_result_order_strictly_decreasing_ages():
    lst = [("M", 10), ("F", 90), ("M", 55), ("F", 33), ("M", 77)]
    result = sort_age(lst)
    ages = [p[1] for p in result]
    assert ages == sorted(ages, reverse=True)


def test_tuples_preserved():
    lst = [("M", 23), ("F", 19), ("M", 30)]
    result = sort_age(lst)
    for person in result:
        assert isinstance(person, tuple)
        assert len(person) == 2
