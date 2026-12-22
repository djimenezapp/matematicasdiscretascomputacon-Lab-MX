"""Grupos finitos: axiomas, órdenes, subgrupos e isomorfismo."""
from itertools import combinations, permutations, product
from math import gcd

def es_grupo(G, op):
    G = list(G)
    if any(op(a, b) not in G for a in G for b in G):
        return "no es cerrado"
    if any(op(op(a, b), c) != op(a, op(b, c)) for a in G for b in G for c in G):
        return "no es asociativo"
    neutros = [e for e in G if all(op(e, a) == a == op(a, e) for a in G)]
    if not neutros:
        return "no tiene neutro"
    e = neutros[0]
    sin = [a for a in G if not any(op(a, b) == e == op(b, a) for b in G)]
    return f"sin inverso: {sin}" if sin else "es grupo"

def orden(a, op, e):
    k, x = 1, a
    while x != e:
        x, k = op(x, a), k + 1
    return k

def subgrupos(G, op, e):
    """En un grupo finito basta: contiene a e y es cerrado."""
    G, resto = list(G), [g for g in G if g != e]
    return [(e,) + c for r in range(len(G)) for c in combinations(resto, r)
            if len(G) % (r + 1) == 0
            and all(op(a, b) in (e,) + c for a in (e,) + c for b in (e,) + c)]

mas = lambda n: lambda a, b: (a + b) % n
por = lambda n: lambda a, b: a * b % n
print("(Z_5 - {0}, x):", es_grupo(range(1, 5), por(5)))
print("(Z_6 - {0}, x):", es_grupo(range(1, 6), por(6)))
print("U(8):          ", es_grupo([a for a in range(8) if gcd(a, 8) == 1], por(8)))
print("Subgrupos de Z_9:", subgrupos(range(9), mas(9), 0))
print("Generadores de Z_8:", [a for a in range(8) if orden(a, mas(8), 0) == 8])

S3 = list(permutations(range(3)))
comp = lambda s, t: tuple(s[t[i]] for i in range(3))      # s o t: primero t
print("Órdenes en S3:", sorted(orden(s, comp, (0, 1, 2)) for s in S3))
print("Subgrupos de S3, por tamaño:", [len(H) for H in subgrupos(S3, comp, (0, 1, 2))])

def ordenes_producto(m, n):
    op = lambda x, y: ((x[0] + y[0]) % m, (x[1] + y[1]) % n)
    return sorted(orden(x, op, (0, 0)) for x in product(range(m), range(n)))

print("Z2 x Z2:", ordenes_producto(2, 2), "| Z4:", [1, 2, 4, 4])
print("Z2 x Z3:", ordenes_producto(2, 3), "| Z6:",
      sorted(orden(a, mas(6), 0) for a in range(6)))
