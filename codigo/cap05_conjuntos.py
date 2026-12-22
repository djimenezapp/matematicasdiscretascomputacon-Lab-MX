"""Conjuntos: operaciones, conjunto potencia y búsqueda de contraejemplos."""
from itertools import chain, combinations, product

def potencia(A):
    A = sorted(A)
    return {frozenset(c) for c in
            chain.from_iterable(combinations(A, r) for r in range(len(A) + 1))}

U = frozenset(range(3))
subconjuntos = sorted(potencia(U), key=lambda s: (len(s), sorted(s)))
print("Partes de {0,1,2}:", [sorted(s) for s in subconjuntos])

def revisa(nombre, propiedad, k=3):
    """Prueba la propiedad con todas las k-tuplas de subconjuntos de U."""
    for t in product(subconjuntos, repeat=k):
        if not propiedad(*t):
            print(f"{nombre}: FALSA con", *[set(s) or "{}" for s in t])
            return
    print(f"{nombre}: sin contraejemplo en U = {{0,1,2}}")

revisa("(A u B)^c = A^c n B^c", lambda A, B: U - (A | B) == (U - A) & (U - B), 2)
revisa("A - (B - C) = (A - B) - C", lambda A, B, C: A - (B - C) == (A - B) - C)
revisa("A - (B n C) = (A-B) u (A-C)", lambda A, B, C: A - (B & C) == (A - B) | (A - C))
revisa("(A x B)^c = A^c x B^c",
       lambda A, B: set(product(U, U)) - set(product(A, B))
                    == set(product(U - A, U - B)), 2)
revisa("P(A u B) = P(A) u P(B)",
       lambda A, B: potencia(A | B) == potencia(A) | potencia(B), 2)
