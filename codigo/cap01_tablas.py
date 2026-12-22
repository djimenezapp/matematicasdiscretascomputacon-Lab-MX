"""Tablas de verdad: clasifica fórmulas y comprueba equivalencias."""
from itertools import product

def si(p, q):            # condicional: sólo falla en verdadero -> falso
    return (not p) or q

def tabla(formula, n):
    """Lista de (valores, resultado) para una fórmula de n variables."""
    return [(v, bool(formula(*v))) for v in product([False, True], repeat=n)]

def clasifica(formula, n):
    resultados = {r for _, r in tabla(formula, n)}
    if resultados == {True}:
        return "tautología"
    return "contradicción" if resultados == {False} else "contingencia"

def equivalentes(f, g, n):
    return tabla(f, n) == tabla(g, n)

c = lambda p, q, r: (p and q) or ((not q) and r)
print("p q r | (p y q) o (no q y r)")
for v, res in tabla(c, 3):
    print(*map(int, v), "|", int(res))

print("p -> (p o q):          ", clasifica(lambda p, q: si(p, p or q), 2))
print("(p y no q) y (no p o q):",
      clasifica(lambda p, q: (p and not q) and ((not p) or q), 2))
print("(p -> q) -> (p y q):    ",
      clasifica(lambda p, q: si(si(p, q), p and q), 2))
print("¿p -> (q -> r) equivale a (p y q) -> r?",
      equivalentes(lambda p, q, r: si(p, si(q, r)),
                   lambda p, q, r: si(p and q, r), 3))
print("¿(p -> q) -> r equivale a (p y q) -> r?",
      equivalentes(lambda p, q, r: si(si(p, q), r),
                   lambda p, q, r: si(p and q, r), 3))
