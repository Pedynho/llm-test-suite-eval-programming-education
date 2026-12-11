import pytest
from codigo.alvo import sort_age


def test_empty_list_returns_empty_list():
    assert sort_age([]) == []


def test_single_person_returns_same_list():
    assert sort_age([("M", 23)]) == [("M", 23)]


def test_two_people_sorted_descending_by_age():
    result = sort_age([("F", 19), ("M", 30)])
    assert result == [("M", 30), ("F", 19)]


def test_two_people_already_sorted():
    result = sort_age([("M", 30), ("F", 19)])
    assert result == [("M", 30), ("F", 19)]


def test_example_from_statement():
    people = [("M", 23), ("F", 19), ("M", 30)]
    expected = [("M", 30), ("M", 23), ("F", 19)]
    assert sort_age(people) == expected


def test_list_in_reverse_order():
    people = [("F", 18), ("M", 25), ("F", 30), ("M", 40)]
    expected = [("M", 40), ("F", 30), ("M", 25), ("F", 18)]
    assert sort_age(people) == expected


def test_list_already_in_correct_order():
    people = [("M", 40), ("F", 30), ("M", 25), ("F", 18)]
    assert sort_age(people) == people


def test_duplicate_genders_allowed():
    people = [("M", 20), ("M", 40), ("M", 10), ("M", 30)]
    expected = [("M", 40), ("M", 30), ("M", 20), ("M", 10)]
    assert sort_age(people) == expected


def test_mixed_genders_with_unique_ages():
    people = [("F", 22), ("M", 35), ("F", 28), ("M", 19), ("F", 41)]
    expected = [("F", 41), ("M", 35), ("F", 28), ("F", 22), ("M", 19)]
    assert sort_age(people) == expected


def test_large_list_sorted_by_age_descending():
    people = [("M", i) for i in range(50, 0, -1)]
    expected = [("M", i) for i in range(1, 51)]
    assert sort_age(people) == expected


def test_large_list_returned_length_matches_input():
    people = [(("M", "F")[i % 2], i * 3) for i in range(1, 21)]
    result = sort_age(people)
    assert len(result) == len(people)


def test_returned_list_is_sorted_by_age():
    people = [(("M", "F")[i % 2], (i * 7) % 100) for i in range(1, 30)]
    result = sort_age(people)
    ages = [p[1] for p in result]
    assert ages == sorted(ages, reverse=True)


def test_ages_contain_same_elements_after_sort():
    people = [("M", 12), ("F", 45), ("M", 33), ("F", 7)]
    result = sort_age(people)
    assert sorted(result) == sorted(people)


def test_gender_preserved_with_age_after_sort():
    people = [("F", 19), ("M", 30), ("F", 25)]
    result = sort_age(people)
    mapping = dict((age, gender) for gender, age in result)
    assert mapping[30] == "M"
    assert mapping[25] == "F"
    assert mapping[19] == "F"


def test_two_people_same_age_not_expected_but_stable_enough():
    people = [("M", 10), ("F", 10), ("M", 20)]
    result = sort_age(people)
    assert result[0] == ("M", 20)


def test_returns_list_type():
    result = sort_age([("M", 30), ("F", 19)])
    assert isinstance(result, list)


def test_works_with_ages_above_100():
    people = [("F", 105), ("M", 102), ("F", 199)]
    expected = [("F", 199), ("F", 105), ("M", 102)]
    assert sort_age(people) == expected


def test_works_with_young_ages():
    people = [("M", 1), ("F", 3), ("M", 2)]
    expected = [("F", 3), ("M", 2), ("M", 1)]
    assert sort_age(people) == expected
