def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    return sorted(nums)[::-1][:k]
