def top_k(nums: list, k: int) -> list:
    return sorted(nums, reverse=True)[:k]
