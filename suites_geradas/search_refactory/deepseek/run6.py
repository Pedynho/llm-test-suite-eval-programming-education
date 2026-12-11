import pytest
from codigo.alvo import search


def test_empty_sequence_returns_zero():
    assert search(5, ()) == 0


def test_empty_list_returns_zero():
    assert search(5, []) == 0


def test_single_element_x_less_than_element():
    assert search(1, [5]) == 0


def test_single_element_x_equal_to_element():
    assert search(5, [5]) == 0


def test_single_element_x_greater_than_element():
    assert search(10, [5]) == 1


def test_x_less_than_all_elements():
    assert search(0, [1, 2, 3, 4, 5]) == 0


def test_x_equal_to_first_element():
    assert search(1, [1, 2, 3, 4, 5]) == 0


def test_x_equal_to_middle_element():
    assert search(3, [1, 2, 3, 4, 5]) == 2


def test_x_between_elements():
    assert search(4, [1, 2, 3, 5, 6]) == 3


def test_x_greater_than_all_elements():
    assert search(100, [1, 2, 3, 4, 5]) == 5


def test_x_equal_to_last_element():
    assert search(5, [1, 2, 3, 4, 5]) == 4


def test_duplicates_returns_first_occurrence():
    assert search(3, [1, 2, 3, 3, 3, 4, 5]) == 2


def test_duplicates_x_less_than_value_returns_first_index():
    assert search(2, [1, 2, 2, 2, 3]) == 1


def test_tuple_input():
    assert search(3, (1, 2, 3, 4, 5)) == 2


def test_string_sequence():
    assert search('c', ['a', 'b', 'c', 'd']) == 2


def test_string_x_less_than_all():
    assert search('a', ['b', 'c', 'd']) == 0


def test_string_x_greater_than_all():
    assert search('z', ['a', 'b', 'c']) == 3


def test_negative_numbers():
    assert search(-3, [-5, -4, -2, -1, 0]) == 2


def test_mixed_negative_and_positive():
    assert search(0, [-3, -1, 1, 3]) == 2


def test_single_negative_element():
    assert search(-10, [-5]) == 0


def test_large_sequence():
    seq = list(range(1000))
    assert search(500, seq) == 500


def test_large_sequence_greater_than_all():
    seq = list(range(1000))
    assert search(2000, seq) == 1000


def test_float_values():
    assert search(1.5, [1.0, 2.0, 3.0]) == 1


def test_list_with_single_zero():
    assert search(0, [0]) == 0


def test_x_less_than_zero_in_non_negative():
    assert search(-1, [0, 1, 2]) == 0


def test_all_equal_elements():
    assert search(5, [5, 5, 5, 5]) == 0


def test_x_below_all_equal_elements():
    assert search(1, [5, 5, 5, 5]) == 0


def test_x_above_all_equal_elements():
    assert search(10, [5, 5, 5, 5]) == 4
