import pytest
from codigo.alvo import sort_age


def test_single_person():
    assert sort_age([("M", 25)]) == [("M", 25)]


def test_empty_list():
    assert sort_age([]) == []


def test_example_from_statement():
    people = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(people) == [("M", 30), ("M", 23), ("F", 19)]


def test_already_sorted_descending():
    people = [("F", 40), ("M", 30), ("F", 20), ("M", 10)]
    assert sort_age(people) == [("F", 40), ("M", 30), ("F", 20), ("M", 10)]


def test_sorted_ascending_input():
    people = [("M", 10), ("F", 20), ("M", 30), ("F", 40)]
    assert sort_age(people) == [("F", 40), ("M", 30), ("F", 20), ("M", 10)]


def test_two_people():
    assert sort_age([("F", 18), ("M", 22)]) == [("M", 22), ("F", 18)]


def test_returns_list_type():
    result = sort_age([("M", 23), ("F", 19)])
    assert isinstance(result, list)


def test_preserves_tuples_and_genders():
    people = [("F", 50), ("M", 20), ("F", 35), ("M", 45)]
    result = sort_age(people)
    assert result == [("F", 50), ("M", 45), ("F", 35), ("M", 20)]
    for item in result:
        assert isinstance(item, tuple)
        assert len(item) == 2


def test_all_same_gender():
    people = [("M", 15), ("M", 60), ("M", 25), ("M", 40)]
    assert sort_age(people) == [("M", 60), ("M", 40), ("M", 25), ("M", 15)]


def test_large_list_order_not_mutated_structure():
    people = [("F", i % 2 and i or i) for i in range(1, 21)]
    ages = [p[1] for p in sort_age(list(people))]
    assert ages == sorted([p[1] for p in people], reverse=True)
