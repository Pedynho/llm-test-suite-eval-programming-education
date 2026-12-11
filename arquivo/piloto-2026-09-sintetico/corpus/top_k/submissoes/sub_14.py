def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    vistos = sorted(set(nums), reverse=True)
    return vistos[:k]
