def euclides_extendido(a, b):
    """
    Devuelve el MCD de a y b, junto con los valores x e y
    que resuelven la ecuación: a*x + b*y = MCD.
    """
    if b == 0:
        return a, 1, 0

    mcd, x1, y1 = euclides_extendido(b, a % b)

    x = y1
    y = x1 - (a // b) * y1

    return mcd, x, y
