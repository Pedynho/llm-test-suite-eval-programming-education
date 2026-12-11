import ast
import builtins
import inspect
import random

import pytest

from codigo.alvo import top_k


def _expected(lst, k):
    return sorted(lst, reverse=True)[:k]


def test_top_k_basic_example():
    assert top_k([1, 5, 3, 9, 7], 3) == [9, 7, 5]


def test_top_k_returns_list_type():
    result = top_k([4, 2, 8], 2)
    assert isinstance(result, list)


def test_top_k_k_equals_one_returns_maximum():
    assert top_k([3, 10, 2, 8], 1) == [10]


def test_top_k_k_equals_length_returns_all_descending():
    assert top_k([3, 1, 4, 1, 5, 9, 2], 7) == [9, 5, 4, 3, 2, 1, 1]


def test_top_k_k_zero_returns_empty_list():
    assert top_k([3, 1, 2], 0) == []


def test_top_k_single_element_list():
    assert top_k([42], 1) == [42]


def test_top_k_with_duplicates_keeps_repeated_values():
    assert top_k([5, 1, 5, 3, 5], 2) == [5, 5]


def test_top_k_with_duplicates_mixed():
    assert top_k([4, 4, 2, 7, 7, 1], 4) == [7, 7, 4, 4]


def test_top_k_all_equal_elements():
    assert top_k([2, 2, 2, 2], 3) == [2, 2, 2]


def test_top_k_with_negative_numbers():
    assert top_k([-5, -1, -10, -3], 2) == [-1, -3]


def test_top_k_with_mixed_positive_and_negative():
    assert top_k([-2, 0, 3, -7, 5, 1], 3) == [5, 3, 1]


def test_top_k_with_zeros():
    assert top_k([0, 0, -1, 0], 2) == [0, 0]


def test_top_k_already_sorted_ascending_input():
    assert top_k([1, 2, 3, 4, 5, 6], 3) == [6, 5, 4]


def test_top_k_already_sorted_descending_input():
    assert top_k([10, 8, 6, 4, 2], 3) == [10, 8, 6]


def test_top_k_large_numbers():
    assert top_k([10**9, -10**9, 123456789, 987654321], 2) == [10**9, 987654321]


def test_top_k_result_is_in_descending_order():
    data = [15, 3, 27, 8, 19, 42, 1, 33]
    result = top_k(list(data), 5)
    assert all(result[i] >= result[i + 1] for i in range(len(result) - 1))


def test_top_k_result_has_length_k():
    data = [9, 4, 6, 2, 8, 1]
    assert len(top_k(list(data), 4)) == 4


@pytest.mark.parametrize("seed", range(10))
def test_top_k_random_lists_match_expected(seed):
    rng = random.Random(seed)
    size = rng.randint(1, 50)
    data = [rng.randint(-100, 100) for _ in range(size)]
    k = rng.randint(0, size)
    assert top_k(list(data), k) == _expected(data, k)


def test_top_k_does_not_call_builtin_sorted(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("sorted() nao pode ser usado")

    monkeypatch.setattr(builtins, "sorted", forbidden)
    assert top_k([3, 8, 1, 6], 2) == [8, 6]


def test_top_k_source_does_not_use_sort_or_sorted():
    import codigo.alvo as modulo

    source = inspect.getsource(modulo)
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name):
                assert func.id != "sorted", "Uso de sorted() nao permitido"
            if isinstance(func, ast.Attribute):
                assert func.attr != "sort", "Uso de .sort() nao permitido"
        if isinstance(node, ast.Name):
            assert node.id != "sorted", "Referencia a sorted nao permitida"
        if isinstance(node, ast.Attribute):
            assert node.attr != "sort", "Referencia a .sort nao permitida"
