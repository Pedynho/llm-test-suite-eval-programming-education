import heapq
def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    return heapq.nlargest(k, nums)
