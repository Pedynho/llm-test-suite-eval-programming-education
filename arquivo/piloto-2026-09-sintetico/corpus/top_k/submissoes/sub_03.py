def top_k(nums: list, k: int) -> list:
    if k <= 0:
        return []
    copia = list(nums)
    resultado = []
    while copia and len(resultado) < k:
        maior = copia[0]
        for x in copia:
            if x > maior:
                maior = x
        resultado.append(maior)
        copia.remove(maior)
    return resultado
