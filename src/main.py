from simple import euclides
from extended import euclides_extendido


def main():
    casos = [
        (48, 18),
        (30, 21),
        (120, 23),
        (252, 198),
        (124124234, 128731298731),
    ]

    print("=" * 60)
    print("      Pruebas algorimto Euclides y Euclides extendido enfoque RSA")
    print("=" * 60)

    for e, phi_n in casos:
        print(f"\nClave pública (e): {e}")
        print(f"φ(n): {phi_n}")

        print("\n1. ALGORITMO DE EUCLIDES")
        print("-" * 70)

        mcd = euclides(e, phi_n)

        print(f"MCD({e}, {phi_n}) = {mcd}")

        if mcd == 1:
            print("e y φ(n) son coprimos.")
        else:
            print("e y φ(n) no son coprimos.")
            continue

        print("\n2.EUCLIDES EXTENDIDO")
        print("-" * 70)

        mcd, x, y = euclides_extendido(e, phi_n)

        print("Coeficientes:")
        print(f"x = {x}")
        print(f"y = {y}")

        print("\nVerificación:")
        print(f"{e}·({x}) + {phi_n}·({y}) = {e*x + phi_n*y}")

        d = x % phi_n

        print("\nAplicación en RSA:")
        print(f"d = {x} mod {phi_n}")
        print(f"d = {d}")

        print("\nComprobación del inverso modular:")
        print(f"({e} × {d}) mod {phi_n} = {(e * d) % phi_n}")

        print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
