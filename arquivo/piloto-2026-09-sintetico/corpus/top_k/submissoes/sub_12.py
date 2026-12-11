def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    maior = max(nums)
    return [maior] * min(k, len(nums))
