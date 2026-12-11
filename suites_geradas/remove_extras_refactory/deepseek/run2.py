import pytest
from codigo.alvo import remove_extras


def test_returns_new_list_with_duplicates_removed():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_preserves_first_occurrence_order():
    assert remove_extras([1, 2, 3, 1, 2, 3, 1]) == [1, 2, 3]


def test_empty_list():
    assert remove_extras([]) == []


def test_single_element():
    assert remove_extras([7]) == [7]


def test_all_duplicates():
    assert remove_extras([4, 4, 4, 4]) == [4]


def test_all_unique():
    assert remove_extras([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_with_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_with_mixed_types():
    assert remove_extras([1, "a", 1, "b", "a", 2]) == [1, "a", "b", 2]


def test_with_booleans_and_ints():
    result = remove_extras([True, 1, 0, False, 2])
    assert result == [True, 0, 2] or result == [1, 0, 2]


def test_does_not_modify_input_list():
    original = [3, 1, 3, 2, 1]
    copy = original[:]
    remove_extras(original)
    assert original == copy


def test_returns_new_list_object():
    original = [1, 2, 3]
    result = remove_extras(original)
    assert result is not original


def test_with_negative_numbers():
    assert remove_extras([-1, -2, -1, -3, -2]) == [-1, -2, -3]


def test_with_floats():
    assert remove_extras([1.5, 2.5, 1.5, 3.5]) == [1.5, 2.5, 3.5]


def test_large_list():
    lst = list(range(100)) + list(range(100))
    assert remove_extras(lst) == list(range(100))
