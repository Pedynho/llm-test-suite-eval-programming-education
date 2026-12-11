import pytest
from codigo.alvo import remove_extras


def test_empty_list_returns_empty_list():
    assert remove_extras([]) == []


def test_single_element_list_unchanged():
    assert remove_extras([7]) == [7]


def test_no_duplicates_returns_same_elements():
    assert remove_extras([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_example_from_statement():
    assert remove_extras([5, 2, 1, 2, 3]) == [5, 2, 1, 3]


def test_all_duplicates_returns_single_element():
    assert remove_extras([4, 4, 4, 4]) == [4]


def test_preserves_order_of_first_occurrences():
    assert remove_extras([3, 1, 3, 2, 1, 2]) == [3, 1, 2]


def test_duplicates_at_end():
    assert remove_extras([1, 2, 3, 1, 2, 3]) == [1, 2, 3]


def test_duplicates_at_beginning():
    assert remove_extras([9, 9, 8, 7]) == [9, 8, 7]


def test_strings_in_list():
    assert remove_extras(["a", "b", "a", "c", "b"]) == ["a", "b", "c"]


def test_mixed_types_in_list():
    assert remove_extras([1, "1", 1, "1", 2]) == [1, "1", 2]


def test_returns_new_list_not_input():
    original = [1, 2, 1, 3]
    result = remove_extras(original)
    assert result == [1, 2, 3]
    assert result is not original


def test_input_list_not_modified():
    original = [1, 2, 1, 3]
    remove_extras(original)
    assert original == [1, 2, 1, 3]


def test_boolean_and_int_treated_as_equal():
    assert remove_extras([True, 1, False, 0]) == [True, False]


def test_none_values_deduplicated():
    assert remove_extras([None, 1, None, 2, None]) == [None, 1, 2]


def test_long_list_with_many_duplicates():
    lst = list(range(50)) + list(range(50))
    assert remove_extras(lst) == list(range(50))


def test_nested_lists_deduplicated():
    assert remove_extras([[1, 2], [1, 2], [3]]) == [[1, 2], [3]]


def test_tuples_deduplicated():
    assert remove_extras([(1, 2), (1, 2), (3, 4)]) == [(1, 2), (3, 4)]
