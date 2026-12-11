import pytest
from codigo.alvo import sort_age


def test_empty_list():
    assert sort_age([]) == []


def test_single_element():
    assert sort_age([("M", 23)]) == [("M", 23)]


def test_two_elements_already_sorted():
    assert sort_age([("M", 30), ("F", 19)]) == [("M", 30), ("F", 19)]


def test_two_elements_needs_swap():
    assert sort_age([("F", 19), ("M", 30)]) == [("M", 30), ("F", 19)]


def test_example_from_statement():
    assert sort_age([("M", 23), ("F", 19), ("M", 30)]) == [
        ("M", 30),
        ("M", 23),
        ("F", 19),
    ]


def test_reverse_sorted_input():
    lst = [("F", 10), ("M", 20), ("F", 30), ("M", 40)]
    assert sort_age(lst) == [("M", 40), ("F", 30), ("M", 20), ("F", 10)]


def test_already_sorted_input():
    lst = [("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(lst) == [("F", 40), ("M", 30), ("F", 20), ("M", 10)]


def test_unsorted_input():
    lst = [("F", 25), ("M", 40), ("F", 10), ("M", 30), ("F", 50)]
    assert sort_age(lst) == [
        ("F", 50),
        ("M", 40),
        ("M", 30),
        ("F", 25),
        ("F", 10),
    ]


def test_gender_does_not_affect_sorting():
    lst = [("M", 15), ("M", 25), ("F", 35), ("F", 45)]
    assert sort_age(lst) == [("F", 45), ("F", 35), ("M", 25), ("M", 15)]


def test_large_numbers():
    lst = [("M", 1000000), ("F", 999999), ("M", 1)]
    assert sort_age(lst) == [("M", 1000000), ("F", 999999), ("M", 1)]


def test_returns_list():
    result = sort_age([("M", 1), ("F", 2)])
    assert isinstance(result, list)


def test_length_preserved():
    lst = [("M", 5), ("F", 3), ("M", 4), ("F", 1), ("M", 2)]
    assert len(sort_age(lst)) == len(lst)


def test_all_ages_descending():
    lst = [("F", 12), ("M", 45), ("F", 33), ("M", 7), ("F", 28)]
    result = sort_age(lst)
    ages = [person[1] for person in result]
    assert ages == sorted(ages, reverse=True)
