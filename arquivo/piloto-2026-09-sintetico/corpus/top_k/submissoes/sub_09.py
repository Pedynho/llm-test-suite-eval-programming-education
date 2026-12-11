def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    nums.sort(reverse=True)
    return nums[:k]
