"""Recurrencias: valores directos contra la forma cerrada."""
from fractions import Fraction
from functools import lru_cache
from math import log2, sqrt

@lru_cache(None)
def T(n):                       # multiplicación de matrices de Strassen: sumas
    return 0 if n == 1 else 7 * T(n // 2) + 18 * (n // 2)**2

print("n   T(n) por recurrencia   6*7^k - 6*4^k")
for k in range(6):
    print(f"{2**k:<4}{T(2**k):<23}{6 * 7**k - 6 * 4**k}")

def lineal(coef, iniciales, n):
    """t_n = coef[0] t_(n-1) + coef[1] t_(n-2) + ..."""
    t = list(iniciales)
    while len(t) < n:
        t.append(sum(c * t[-i - 1] for i, c in enumerate(coef)))
    return t

print("Raíz doble:  ", lineal([5, -7, 3], [1, 2, 7], 8))
print("3^n - n:     ", [3**n - n for n in range(8)])

fi = (1 + sqrt(5)) / 2
print("Fibonacci:   ", lineal([1, 1], [1, 1], 10))
print("Binet:       ", [round(fi**n / sqrt(5)) for n in range(1, 11)])

armonica = lambda n: sum(Fraction(1, k) for k in range(1, n + 1))
t = Fraction(0)
for n in range(2, 6):
    t += Fraction(2, n)
print("t_5 =", t, "=", 2 * (armonica(5) - 1))

@lru_cache(None)
def mezcla(n):                  # comparaciones de merge sort, n potencia de 2
    return 0 if n == 1 else 2 * mezcla(n // 2) + n - 1

print("Merge sort, n = 1024:", mezcla(1024), "=", int(1024 * log2(1024) - 1024 + 1))
