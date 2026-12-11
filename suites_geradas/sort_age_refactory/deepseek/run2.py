import pytest
from codigo.alvo import sort_age


def test_single_person():
    assert sort_age([("M", 23)]) == [("M", 23)]


def test_two_people_out_of_order():
    assert sort_age([("F", 19), ("M", 30)]) == [("M", 30), ("F", 19)]


def test_two_people_already_sorted():
    assert sort_age([("M", 30), ("F", 19)]) == [("M", 30), ("F", 19)]


def test_example_from_statement():
    assert sort_age([("M", 23), ("F", 19), ("M", 30)]) == [
        ("M", 30),
        ("M", 23),
        ("F", 19),
    ]


def test_reverse_sorted_input():
    people = [("F", 18), ("M", 22), ("F", 25), ("M", 30), ("F", 35)]
    assert sort_age(people) == [
        ("F", 35),
        ("M", 30),
        ("F", 25),
        ("M", 22),
        ("F", 18),
    ]


def test_already_sorted_descending():
    people = [("M", 40), ("F", 35), ("M", 25), ("F", 20)]
    assert sort_age(people) == [("M", 40), ("F", 35), ("M", 25), ("F", 20)]


def test_empty_list():
    assert sort_age([]) == []


def test_gender_does_not_affect_order():
    people = [("F", 10), ("M", 50), ("F", 30), ("M", 20)]
    assert sort_age(people) == [("M", 50), ("F", 30), ("M", 20), ("F", 10)]


def test_all_males():
    people = [("M", 15), ("M", 45), ("M", 33), ("M", 27)]
    assert sort_age(people) == [("M", 45), ("M", 33), ("M", 27), ("M", 15)]


def test_all_females():
    people = [("F", 60), ("F", 12), ("F", 44), ("F", 28)]
    assert sort_age(people) == [("F", 60), ("F", 44), ("F", 28), ("F", 12)]


def test_large_ages():
    people = [("M", 100), ("F", 1), ("M", 999), ("F", 500)]
    assert sort_age(people) == [("M", 999), ("F", 500), ("M", 100), ("F", 1)]


def test_returns_list_type():
    result = sort_age([("M", 5), ("F", 10)])
    assert isinstance(result, list)


def test_does_not_lose_or_duplicate_elements():
    people = [("M", 22), ("F", 31), ("M", 45), ("F", 18)]
    result = sort_age(list(people))
    assert len(result) == len(people)
    assert sorted(result) == sorted(people)


def test_random_permutation():
    people = [
        ("M", 23),
        ("F", 19),
        ("M", 30),
        ("F", 45),
        ("M", 12),
        ("F", 67),
        ("M", 55),
    ]
    expected = [
        ("F", 67),
        ("M", 55),
        ("F", 45),
        ("M", 30),
        ("M", 23),
        ("F", 19),
        ("M", 12),
    ]
    assert sort_age(people) == expected
