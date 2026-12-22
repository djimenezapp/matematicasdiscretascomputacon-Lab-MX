"""Metro CDMX: rutas mínimas (Dijkstra) y árbol generador mínimo (Kruskal).

Vértices: 14 estaciones de transbordo. Peso: número de tramos entre ellas."""
import heapq

ARISTAS = [
    ("Tacubaya", "Balderas", 6), ("Balderas", "Salto del Agua", 1),       # L1
    ("Salto del Agua", "Pino Suárez", 2), ("Pino Suárez", "Candelaria", 2),
    ("Candelaria", "San Lázaro", 1),
    ("Hidalgo", "Bellas Artes", 1), ("Bellas Artes", "Pino Suárez", 3),   # L2
    ("Pino Suárez", "Chabacano", 2),
    ("Guerrero", "Hidalgo", 1), ("Hidalgo", "Balderas", 2),               # L3
    ("Balderas", "Centro Médico", 3),
    ("Morelos", "Candelaria", 1), ("Candelaria", "Jamaica", 2),           # L4
    ("Garibaldi", "Bellas Artes", 1), ("Bellas Artes", "Salto del Agua", 2),  # L8
    ("Salto del Agua", "Chabacano", 3),
    ("Tacubaya", "Centro Médico", 3), ("Centro Médico", "Chabacano", 2),  # L9
    ("Chabacano", "Jamaica", 1),
    ("Guerrero", "Garibaldi", 1), ("Garibaldi", "Morelos", 3),            # LB
    ("Morelos", "San Lázaro", 1),
]
G = {}
for u, v, w in ARISTAS:
    G.setdefault(u, {})[v] = w
    G.setdefault(v, {})[u] = w

def dijkstra(G, s):
    dist, previo, cola = {s: 0}, {}, [(0, s)]
    while cola:
        d, u = heapq.heappop(cola)
        if d > dist[u]:
            continue
        for v, w in G[u].items():
            if d + w < dist.get(v, float("inf")):
                dist[v], previo[v] = d + w, u
                heapq.heappush(cola, (d + w, v))
    return dist, previo

def ruta(previo, t):
    camino = [t]
    while camino[-1] in previo:
        camino.append(previo[camino[-1]])
    return camino[::-1]

def kruskal(vertices, aristas):
    padre = {v: v for v in vertices}
    def raiz(v):
        while padre[v] != v:
            v = padre[v]
        return v
    arbol = []
    for u, v, w in sorted(aristas, key=lambda a: a[2]):
        if raiz(u) != raiz(v):          # no forma ciclo
            padre[raiz(u)] = raiz(v)
            arbol.append((u, v, w))
    return arbol

dist, previo = dijkstra(G, "Tacubaya")
print("Tacubaya -> Morelos:", dist["Morelos"], "tramos")
print("  ", " > ".join(ruta(previo, "Morelos")))
print("Más lejana de Tacubaya:", max(dist.values()), "tramos,",
      [v for v in dist if dist[v] == max(dist.values())])
arbol = kruskal(G, ARISTAS)
print(f"Árbol generador mínimo: {len(arbol)} aristas para {len(G)} vértices,",
      "peso", sum(w for *_, w in arbol))
