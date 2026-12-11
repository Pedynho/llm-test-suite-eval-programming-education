import pytest
from codigo.alvo import sort_age


def test_single_person():
    assert sort_age([("M", 25)]) == [("M", 25)]


def test_empty_list():
    assert sort_age([]) == []


def test_two_people_already_sorted():
    assert sort_age([("M", 30), ("F", 20)]) == [("M", 30), ("F", 20)]


def test_two_people_unsorted():
    assert sort_age([("F", 20), ("M", 30)]) == [("M", 30), ("F", 20)]


def test_example_from_statement():
    assert sort_age([("M", 23), ("F", 19), ("M", 30)]) == [("M", 30), ("M", 23), ("F", 19)]


def test_all_ages_distinct_medium_list():
    lst = [("F", 45), ("M", 12), ("F", 33), ("M", 27), ("F", 60), ("M", 8)]
    expected = [("F", 60), ("F", 45), ("F", 33), ("M", 27), ("M", 12), ("M", 8)]
    assert sort_age(lst) == expected


def test_reverse_sorted_input():
    lst = [("M", 10), ("F", 20), ("M", 30), ("F", 40)]
    expected = [("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(lst) == expected


def test_already_sorted_input():
    lst = [("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(lst) == lst


def test_large_list():
    lst = [("M", i) for i in range(50)]
    expected = [("M", i) for i in range(49, -1, -1)]
    assert sort_age(lst) == expected


def test_returns_list():
    result = sort_age([("M", 23), ("F", 19), ("M", 30)])
    assert isinstance(result, list)


def test_preserves_tuples():
    result = sort_age([("F", 20), ("M", 30)])
    assert all(isinstance(p, tuple) for p in result)
    assert all(len(p) == 2 for p in result)


def test_len_preserved():
    lst = [("M", 23), ("F", 19), ("M", 30), ("F", 40)]
    assert len(sort_age(lst)) == len(lst)


def test_boundary_ages():
    lst = [("F", 0), ("M", 100), ("F", 50)]
    assert sort_age(lst) == [("M", 100), ("F", 50), ("F", 0)]


def test_sorted_descending_by_age():
    lst = [("F", 15), ("M", 22), ("F", 31), ("M", 44), ("F", 57)]
    result = sort_age(lst)
    ages = [p[1] for p in result]
    assert ages == sorted(ages, reverse=True)


def test_sorting_does_not_depend_on_gender():
    lst = [("F", 10), ("F", 30), ("F", 20), ("F", 50), ("F", 40)]
    result = sort_age(lst)
    ages = [p[1] for p in result]
    assert ages == [50, 40, 30, 20, 10]
