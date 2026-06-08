def euclides(a: int, b: int) -> int:
    """
    Calcula el máximo común divisor de a y b
    usando el algoritmo de Euclides recursivo.
    """
    if b == 0:
        return a
    return euclides(b, a % b)
