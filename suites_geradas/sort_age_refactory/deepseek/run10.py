import pytest
from codigo.alvo import sort_age


def test_empty_list():
    assert sort_age([]) == []


def test_single_person():
    assert sort_age([("M", 25)]) == [("M", 25)]


def test_example_from_statement():
    assert sort_age([("M", 23), ("F", 19), ("M", 30)]) == [("M", 30), ("M", 23), ("F", 19)]


def test_already_sorted_descending():
    lst = [("M", 50), ("F", 40), ("M", 30), ("F", 20)]
    assert sort_age(lst) == [("M", 50), ("F", 40), ("M", 30), ("F", 20)]


def test_sorted_ascending():
    lst = [("F", 10), ("M", 20), ("F", 30), ("M", 40)]
    assert sort_age(lst) == [("M", 40), ("F", 30), ("M", 20), ("F", 10)]


def test_two_people():
    assert sort_age([("F", 18), ("M", 60)]) == [("M", 60), ("F", 18)]


def test_all_same_gender():
    lst = [("M", 25), ("M", 15), ("M", 35), ("M", 20)]
    assert sort_age(lst) == [("M", 35), ("M", 25), ("M", 20), ("M", 15)]


def test_all_female():
    lst = [("F", 22), ("F", 19), ("F", 31), ("F", 45)]
    assert sort_age(lst) == [("F", 45), ("F", 31), ("F", 22), ("F", 19)]


def test_negative_and_zero_ages():
    lst = [("M", 0), ("F", -5), ("M", 10), ("F", -10)]
    assert sort_age(lst) == [("M", 10), ("M", 0), ("F", -5), ("F", -10)]


def test_large_ages():
    lst = [("M", 100), ("F", 50), ("M", 200), ("F", 150)]
    assert sort_age(lst) == [("M", 200), ("F", 150), ("M", 100), ("F", 50)]


def test_preserves_gender_with_age():
    result = sort_age([("F", 20), ("M", 30), ("F", 40)])
    assert result == [("F", 40), ("M", 30), ("F", 20)]
    assert result[0] == ("F", 40)
    assert result[1] == ("M", 30)
    assert result[2] == ("F", 20)


def test_many_people():
    lst = [("M", i * 7 % 50) for i in range(10)]
    result = sort_age(lst)
    ages = [p[1] for p in result]
    assert ages == sorted(ages, reverse=True)


def test_sorting_is_descending_by_age():
    import random
    random.seed(42)
    ages = random.sample(range(1, 1000), 20)
    lst = [("M" if i % 2 == 0 else "F", age) for i, age in enumerate(ages)]
    result = sort_age(lst)
    result_ages = [p[1] for p in result]
    assert result_ages == sorted(ages, reverse=True)


def test_return_type_is_list():
    result = sort_age([("M", 20), ("F", 15)])
    assert isinstance(result, list)


def test_contains_all_original_elements():
    lst = [("M", 23), ("F", 19), ("M", 30)]
    result = sort_age(lst)
    assert sorted(result) == sorted(lst)
    assert len(result) == len(lst)


def test_two_elements_swap():
    assert sort_age([("F", 5), ("M", 10)]) == [("M", 10), ("F", 5)]


def test_two_elements_no_swap():
    assert sort_age([("M", 10), ("F", 5)]) == [("M", 10), ("F", 5)]
