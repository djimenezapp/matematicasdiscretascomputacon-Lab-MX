"""Funciones entre conjuntos finitos, numeración de Q y diagonal de Cantor."""
from fractions import Fraction
from math import gcd

def tipo(f, B):
    """f es un diccionario dominio -> valor; B es el codominio."""
    iny = len(set(f.values())) == len(f)
    sob = set(f.values()) == set(B)
    return {(1, 1): "biyectiva", (1, 0): "inyectiva", (0, 1): "sobreyectiva",
            (0, 0): "ni inyectiva ni sobreyectiva"}[iny, sob]

f = {1: "a", 2: "b", 3: "c"}
g = {1: "a", 2: "a", 3: "b"}
print("f:", tipo(f, "abc"), "| g:", tipo(g, "ab"), "| g sobre abc:", tipo(g, "abc"))
print("f inversa:", {v: k for k, v in f.items()})

z = lambda n: n // 2 if n % 2 == 0 else (1 - n) // 2      # biyección Z+ -> Z
print("Z numerado:", [z(n) for n in range(1, 12)])

def racionales(cuantos):
    """Q ordenado por altura |p| + q, con p/q irreducible y q > 0."""
    lista, h = [], 1
    while len(lista) < cuantos:
        for p in range(-h + 1, h):
            q = h - abs(p)
            if gcd(p, q) == 1:
                lista.append(Fraction(p, q))
        h += 1
    return lista[:cuantos]

print("Q numerado:", ", ".join(map(str, racionales(15))))

tabla = ["1415926535", "7182818284", "4142135623", "6931471805", "5772556649"]
diagonal = "".join("5" if fila[i] != "5" else "4" for i, fila in enumerate(tabla))
print("Diagonal de Cantor: 0." + diagonal + "... difiere de cada renglón")
