"""Grafos: recorridos, circuitos eulerianos y prueba de isomorfismo."""
from collections import deque
from itertools import permutations

def grafo(aristas):
    G = {}
    for u, v in aristas:
        G.setdefault(u, set()).add(v)
        G.setdefault(v, set()).add(u)
    return G

def bfs(G, s):
    """Distancia (número de aristas) desde s a cada vértice alcanzable."""
    dist, cola = {s: 0}, deque([s])
    while cola:
        u = cola.popleft()
        for v in sorted(G[u]):
            if v not in dist:
                dist[v] = dist[u] + 1
                cola.append(v)
    return dist

def circuito_euler(G):
    """Algoritmo de Hierholzer; None si algún grado es impar o G no es conexo."""
    if any(len(G[v]) % 2 for v in G) or len(bfs(G, min(G))) < len(G):
        return None
    H = {v: set(G[v]) for v in G}
    pila, circuito = [min(G)], []
    while pila:
        u = pila[-1]
        if H[u]:
            v = min(H[u])
            H[u].remove(v); H[v].remove(u)
            pila.append(v)
        else:
            circuito.append(pila.pop())
    return circuito[::-1]

def isomorfismo(G, H):
    """Prueba todas las biyecciones (n! casos: sólo para grafos pequeños)."""
    V, W = sorted(G), sorted(H)
    for p in permutations(W):
        f = dict(zip(V, p))
        if all({f[u] for u in G[v]} == H[f[v]] for v in V):
            return f
    return None

mono = grafo(["ab", "bc", "ca", "cd", "de", "ec"])
print("Grados:", {v: len(mono[v]) for v in sorted(mono)})
print("Distancias desde a:", bfs(mono, "a"))
print("Circuito euleriano:", "-".join(circuito_euler(mono)))
print("K4 tiene circuito euleriano:",
      circuito_euler(grafo(["ab", "ac", "ad", "bc", "bd", "cd"])) is not None)

cuadros = ["12", "23", "34", "41", "56", "67", "78", "85"]
G1 = grafo(cuadros + ["15", "37"])       # unidos por esquinas opuestas
G2 = grafo(cuadros + ["15", "26"])       # unidos por esquinas contiguas
print("Grados iguales:", sorted(map(len, G1.values())) == sorted(map(len, G2.values())))
print("¿G1 y G2 isomorfos?", isomorfismo(G1, G2) is not None)
