import pytest
from codigo.alvo import remove_extras


def test_remove_extras_empty_list():
    assert remove_extras([]) == []


def test_remove_extras_single_element():
    assert remove_extras([42]) == [42]


def test_remove_extras_no_duplicates():
    assert remove_extras([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_remove_extras_example_from_statement():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_remove_extras_all_same_elements():
    assert remove_extras([7, 7, 7, 7]) == [7]


def test_remove_extras_preserves_first_occurrence_order():
    assert remove_extras([3, 1, 3, 2, 1, 4, 2]) == [3, 1, 2, 4]


def test_remove_extras_duplicates_adjacent():
    assert remove_extras([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_remove_extras_strings():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_remove_extras_mixed_types():
    assert remove_extras([1, "1", 1, "1", 2]) == [1, "1", 2]


def test_remove_extras_does_not_mutate_input():
    original = [5, 2, 1, 2, 3]
    copy = list(original)
    remove_extras(original)
    assert original == copy


def test_remove_extras_returns_new_list():
    original = [1, 2, 3]
    result = remove_extras(original)
    assert result is not original


def test_remove_extras_with_none_and_bool():
    assert remove_extras([None, True, None, False, True]) == [None, True, False]


def test_remove_extras_large_list_with_many_duplicates():
    lst = list(range(100)) * 10
    result = remove_extras(lst)
    assert result == list(range(100))
