def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    ordenado = sorted(nums)
    ordenado.reverse()
    return ordenado[:k]
