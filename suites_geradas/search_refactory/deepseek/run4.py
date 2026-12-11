import pytest
from codigo.alvo import search


def test_empty_sequence_returns_zero():
    assert search(5, ()) == 0


def test_empty_list_returns_zero():
    assert search(5, []) == 0


def test_x_less_than_all_returns_zero():
    assert search(1, [2, 3, 4, 5]) == 0


def test_x_greater_than_all_returns_length():
    assert search(10, [1, 2, 3, 4]) == 4


def test_x_equal_to_first_element():
    assert search(1, [1, 2, 3, 4]) == 0


def test_x_equal_to_middle_element():
    assert search(3, [1, 2, 3, 4, 5]) == 2


def test_x_equal_to_last_element():
    assert search(5, [1, 2, 3, 4, 5]) == 4


def test_x_between_elements_returns_insertion_index():
    assert search(3, [1, 2, 4, 5]) == 2


def test_x_between_first_and_second():
    assert search(2, [1, 3, 4, 5]) == 1


def test_x_less_than_first():
    assert search(0, [1, 2, 3]) == 0


def test_single_element_equal():
    assert search(5, [5]) == 0


def test_single_element_less():
    assert search(3, [5]) == 0


def test_single_element_greater():
    assert search(7, [5]) == 1


def test_duplicates_returns_first_matching_index():
    assert search(3, [1, 3, 3, 3, 5]) == 1


def test_x_equal_to_duplicate_values_at_start():
    assert search(1, [1, 1, 1, 2, 3]) == 0


def test_with_tuple_input():
    assert search(3, (1, 2, 4, 5)) == 2


def test_with_tuple_input_greater_than_all():
    assert search(10, (1, 2, 3)) == 3


def test_with_strings():
    assert search('c', ['a', 'b', 'd', 'e']) == 2


def test_with_strings_less_than_all():
    assert search('a', ['b', 'c', 'd']) == 0


def test_with_negative_numbers():
    assert search(-3, [-5, -4, -2, -1]) == 2


def test_with_negative_numbers_less_than_all():
    assert search(-10, [-5, -4, -2]) == 0


def test_with_floats():
    assert search(2.5, [1.0, 2.0, 3.0, 4.0]) == 2


def test_large_sequence():
    seq = list(range(1000))
    assert search(500, seq) == 500


def test_large_sequence_not_present():
    seq = list(range(0, 1000, 2))
    assert search(501, seq) == 251


def test_returns_integer():
    result = search(3, [1, 2, 3, 4])
    assert isinstance(result, int)
