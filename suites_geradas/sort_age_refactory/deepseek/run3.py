import pytest
from codigo.alvo import sort_age


def test_single_person():
    assert sort_age([("M", 25)]) == [("M", 25)]


def test_two_people_already_sorted():
    assert sort_age([("M", 30), ("F", 20)]) == [("M", 30), ("F", 20)]


def test_two_people_unsorted():
    assert sort_age([("F", 20), ("M", 30)]) == [("M", 30), ("F", 20)]


def test_example_from_statement():
    result = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert result == [("M", 30), ("M", 23), ("F", 19)]


def test_already_sorted_descending():
    lst = [("M", 50), ("F", 40), ("M", 30), ("F", 20)]
    assert sort_age(lst) == [("M", 50), ("F", 40), ("M", 30), ("F", 20)]


def test_ascending_input():
    lst = [("F", 10), ("M", 20), ("F", 30), ("M", 40), ("F", 50)]
    assert sort_age(lst) == [("F", 50), ("M", 40), ("F", 30), ("M", 20), ("F", 10)]


def test_random_order():
    lst = [("M", 25), ("F", 60), ("M", 15), ("F", 45), ("M", 35)]
    assert sort_age(lst) == [("F", 60), ("F", 45), ("M", 35), ("M", 25), ("M", 15)]


def test_all_same_gender():
    lst = [("F", 22), ("F", 40), ("F", 18), ("F", 31)]
    assert sort_age(lst) == [("F", 40), ("F", 31), ("F", 22), ("F", 18)]


def test_large_list():
    lst = [("M", i) for i in range(1, 21)]
    expected = [("M", i) for i in range(20, 0, -1)]
    assert sort_age(lst) == expected


def test_returns_list():
    result = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert isinstance(result, list)


def test_sorted_length_matches_input():
    lst = [("M", 23), ("F", 19), ("M", 30), ("F", 45)]
    result = sort_age(lst)
    assert len(result) == len(lst)


def test_result_is_descending_by_age():
    lst = [("M", 12), ("F", 99), ("M", 55), ("F", 3), ("M", 71)]
    result = sort_age(lst)
    ages = [p[1] for p in result]
    assert ages == sorted(ages, reverse=True)


def test_does_not_lose_elements():
    lst = [("M", 12), ("F", 99), ("M", 55), ("F", 3), ("M", 71)]
    result = sort_age(lst)
    assert sorted(result, key=lambda x: x[1]) == sorted(lst, key=lambda x: x[1])


def test_preserves_tuple_structure():
    lst = [("M", 23), ("F", 19), ("M", 30)]
    result = sort_age(lst)
    for item in result:
        assert isinstance(item, tuple)
        assert len(item) == 2
        assert isinstance(item[0], str)
        assert isinstance(item[1], int)
