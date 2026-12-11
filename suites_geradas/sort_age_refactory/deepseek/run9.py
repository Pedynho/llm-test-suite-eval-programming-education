import pytest
from codigo.alvo import sort_age


def test_sort_age_example_from_statement():
    people = [("M", 23), ("F", 19), ("M", 30)]
    assert sort_age(people) == [("M", 30), ("M", 23), ("F", 19)]


def test_sort_age_single_person():
    assert sort_age([("F", 25)]) == [("F", 25)]


def test_sort_age_empty_list():
    assert sort_age([]) == []


def test_sort_age_already_sorted():
    people = [("M", 40), ("F", 30), ("M", 20)]
    assert sort_age(people) == [("M", 40), ("F", 30), ("M", 20)]


def test_sort_age_reverse_sorted():
    people = [("F", 15), ("M", 25), ("F", 35)]
    assert sort_age(people) == [("F", 35), ("M", 25), ("F", 15)]


def test_sort_age_two_people():
    assert sort_age([("M", 18), ("F", 22)]) == [("F", 22), ("M", 18)]


def test_sort_age_all_same_gender():
    people = [("M", 10), ("M", 50), ("M", 30), ("M", 20)]
    assert sort_age(people) == [("M", 50), ("M", 30), ("M", 20), ("M", 10)]


def test_sort_age_mixed_genders():
    people = [("F", 100), ("M", 1), ("F", 50), ("M", 75)]
    assert sort_age(people) == [("F", 100), ("M", 75), ("F", 50), ("M", 1)]


def test_sort_age_large_ages():
    people = [("M", 1000), ("F", 2000), ("M", 500)]
    assert sort_age(people) == [("F", 2000), ("M", 1000), ("M", 500)]


def test_sort_age_preserves_tuples():
    people = [("M", 5), ("F", 10)]
    result = sort_age(people)
    assert result == [("F", 10), ("M", 5)]
    for item in result:
        assert isinstance(item, tuple)
        assert len(item) == 2


def test_sort_age_many_people():
    people = [("M", i) for i in range(20)]
    expected = [("M", i) for i in range(19, -1, -1)]
    assert sort_age(people) == expected
