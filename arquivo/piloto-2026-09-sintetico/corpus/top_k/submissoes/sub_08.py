def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    return sorted(nums, reverse=True)[:k + 1]
