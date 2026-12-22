"""Relaciones como conjuntos de pares: propiedades, composición y clausura."""
def propiedades(R, A):
    return {
        "reflexiva": all((a, a) in R for a in A),
        "irreflexiva": all((a, a) not in R for a in A),
        "simétrica": all((b, a) in R for a, b in R),
        "asimétrica": all((b, a) not in R for a, b in R),
        "antisimétrica": all(a == b or (b, a) not in R for a, b in R),
        "transitiva": all((a, d) in R for a, b in R for c, d in R if b == c),
    }

def compone(S, R):
    """S o R: primero R, después S."""
    return {(a, c) for a, b in R for b2, c in S if b == b2}

def warshall(M):
    """Clausura transitiva de una matriz booleana, en n^3 pasos."""
    n = len(M)
    W = [fila[:] for fila in M]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                W[i][j] = W[i][j] or (W[i][k] and W[k][j])
    return W

A = range(1, 10)
divide = {(a, b) for a in A for b in A if b % a == 0}
print("Divisibilidad en 1..9:", [p for p, v in propiedades(divide, A).items() if v])

Z = range(-20, 28)             # intervalo simétrico respecto de 7/2
siete = {(x, y) for x in Z for y in Z if x + y == 7}
print("x + y = 7:", [p for p, v in propiedades(siete, Z).items() if v])

R = {(1, 2), (2, 3)}
S = {(2, 5), (3, 6), (3, 7)}
print("S o R =", sorted(compone(S, R)))

M = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [0, 1, 0, 0]]
print("Clausura transitiva:")
for fila in warshall(M):
    print(" ", fila)
