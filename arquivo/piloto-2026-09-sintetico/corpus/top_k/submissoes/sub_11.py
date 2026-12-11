def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    ordenado = sorted(nums, reverse=True)
    resultado = []
    for i in range(k):
        resultado.append(ordenado[i])
    return resultado
