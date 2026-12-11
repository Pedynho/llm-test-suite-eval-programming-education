import random
import pytest

from codigo.alvo import top_k


def test_top_k_returns_k_greatest_values_descending():
    assert top_k([1, 2, 3, 4, 5], 3) == [5, 4, 3]


def test_top_k_k_equals_length_returns_sorted_descending():
    assert top_k([4, 1, 3, 2], 4) == [4, 3, 2, 1]


def test_top_k_k_equals_one_returns_max():
    assert top_k([10, 20, 30, 5], 1) == [30]


def test_top_k_with_duplicates():
    assert top_k([5, 5, 3, 3, 1], 3) == [5, 5, 3]


def test_top_k_all_equal_values():
    assert top_k([7, 7, 7, 7], 2) == [7, 7]


def test_top_k_negative_numbers():
    assert top_k([-1, -5, -3, -2, -4], 3) == [-1, -2, -3]


def test_top_k_mixed_positive_and_negative():
    assert top_k([-10, 0, 5, -3, 8], 2) == [8, 5]


def test_top_k_with_zero():
    assert top_k([0, -1, 1], 3) == [1, 0, -1]


def test_top_k_returns_list():
    result = top_k([3, 1, 2], 2)
    assert isinstance(result, list)


def test_top_k_returns_exactly_k_elements():
    assert len(top_k([9, 1, 8, 2, 7, 3], 4)) == 4


def test_top_k_single_element_list():
    assert top_k([42], 1) == [42]


def test_top_k_does_not_reuse_same_element_twice():
    result = top_k([3, 2, 1], 2)
    assert result == [3, 2]
    assert len(result) == 2


def test_top_k_large_random_list():
    random.seed(1234)
    data = [random.randint(-1000, 1000) for _ in range(200)]
    k = 10
    expected = sorted(data, reverse=True)[:k]
    assert top_k(list(data), k) == expected


def test_top_k_random_list_various_k():
    random.seed(42)
    data = [random.randint(-50, 50) for _ in range(50)]
    for k in range(1, 11):
        expected = sorted(data, reverse=True)[:k]
        assert top_k(list(data), k) == expected


def test_top_k_accepts_list_with_repeated_max():
    assert top_k([4, 4, 4, 1, 2], 3) == [4, 4, 4]


def test_top_k_order_is_strictly_descending_with_distinct_values():
    result = top_k([1, 3, 5, 7, 9, 2, 4, 6, 8, 10], 5)
    assert result == [10, 9, 8, 7, 6]
    for i in range(len(result) - 1):
        assert result[i] >= result[i + 1]
