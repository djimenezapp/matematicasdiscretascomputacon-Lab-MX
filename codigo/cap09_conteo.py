"""Conteo: las fórmulas contra la enumeración completa."""
from itertools import combinations, permutations, product
from math import comb, perm

letras = "ABCDE"
print("Permutaciones de 3 entre 5:", len(list(permutations(letras, 3))), "=", perm(5, 3))
print("Combinaciones de 3 entre 5:", len(list(combinations(letras, 3))), "=", comb(5, 3))
print("Cadenas de longitud 3:     ", len(list(product(letras, repeat=3))), "=", 5**3)

soluciones = sum(1 for x in product(range(11), repeat=4) if sum(x) == 10)
print("x1+x2+x3+x4 = 10, xi >= 0: ", soluciones, "=", comb(13, 3))

divisibles = sum(1 for n in range(1, 1001) if n % 2 == 0 or n % 3 == 0 or n % 5 == 0)
formula = 500 + 333 + 200 - 166 - 100 - 66 + 33
print("Hasta 1000, entre 2, 3 o 5:", divisibles, "=", formula)

n = 5
desarreglos = sum(1 for p in permutations(range(n)) if all(p[i] != i for i in range(n)))
print("Desarreglos de 5:          ", desarreglos)

def coincidencia(k, dias=365):
    """Probabilidad de que k personas no tengan todas cumpleaños distinto."""
    p = 1.0
    for i in range(k):
        p *= (dias - i) / dias
    return 1 - p

k = next(k for k in range(1, 400) if coincidencia(k) > 0.5)
print(f"Cumpleaños: bastan {k} personas (p = {coincidencia(k):.4f})")
