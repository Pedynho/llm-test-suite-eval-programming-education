def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    ordenado = sorted(nums, reverse=True)
    return ordenado[:k]
