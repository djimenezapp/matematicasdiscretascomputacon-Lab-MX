"""Inducción y recursión: comprobar casos no demuestra, pero detecta errores."""
from math import prod
from fractions import Fraction

pruebas = {
    "7 divide a 2^(n+2) + 3^(2n+1)":
        lambda n: (2**(n + 2) + 3**(2*n + 1)) % 7 == 0,
    "6 divide a n^3 + 5n":
        lambda n: (n**3 + 5*n) % 6 == 0,
    "suma de 4r+3 = 2n^2 + 5n":
        lambda n: sum(4*r + 3 for r in range(1, n + 1)) == 2*n*n + 5*n,
    "producto de 1 - 1/k^2 = (n+1)/2n":
        lambda n: prod(1 - Fraction(1, k*k) for k in range(2, n + 1))
                  == Fraction(n + 1, 2*n),
    "n^2 + n + 41 es primo":
        lambda n: all((n*n + n + 41) % d for d in range(2, n + 42)
                      if d < n*n + n + 41),
}
for nombre, P in pruebas.items():
    falla = next((n for n in range(1, 200) if not P(n)), None)
    print(f"{nombre:36s}", "sin fallas hasta 199" if falla is None
          else f"falla en n = {falla}")

def hanoi(n, origen="A", destino="C", auxiliar="B"):
    """Movimientos para pasar n discos; T(n) = 2T(n-1) + 1 = 2^n - 1."""
    if n == 0:
        return []
    return (hanoi(n - 1, origen, auxiliar, destino) + [(origen, destino)]
            + hanoi(n - 1, auxiliar, destino, origen))

print("Hanoi, 3 discos:", " ".join(a + b for a, b in hanoi(3)))
print("Movimientos para n = 1..8:", [len(hanoi(n)) for n in range(1, 9)])
