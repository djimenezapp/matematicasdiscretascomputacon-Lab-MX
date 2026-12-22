"""Clases de equivalencia y orden topológico."""
def clases(A, relacionados):
    """Agrupa los elementos de A; supone que la relación es de equivalencia."""
    bloques = []
    for a in A:
        for bloque in bloques:
            if relacionados(a, bloque[0]):   # basta comparar con un representante
                bloque.append(a)
                break
        else:
            bloques.append([a])
    return bloques

print("Módulo 5:")
for b in clases(range(-5, 10), lambda a, b: (a - b) % 5 == 0):
    print("  ", b)

parejas = [(a, b) for a in range(3) for b in range(3)]
print("(a,b) ~ (c,d) si a+d = b+c:")
for b in clases(parejas, lambda x, y: x[0] + y[1] == x[1] + y[0]):
    print("  ", b, "-> representa a", b[0][0] - b[0][1])

def orden_topologico(prerrequisitos):
    """Ordena las materias respetando los prerrequisitos (algoritmo de Kahn)."""
    faltan = {m: set(p) for m, p in prerrequisitos.items()}
    orden = []
    while faltan:
        libres = sorted(m for m, p in faltan.items() if not p)
        if not libres:
            raise ValueError("hay un ciclo: no es un orden parcial")
        m = libres[0]
        orden.append(m)
        del faltan[m]
        for p in faltan.values():
            p.discard(m)
    return orden

plan = {"Discretas": [], "Programación": [], "Algoritmos": ["Discretas", "Programación"],
        "Bases de Datos": ["Programación", "Discretas"], "Compiladores": ["Algoritmos"],
        "Aprendizaje Automático": ["Algoritmos", "Bases de Datos"]}
print("Un orden posible:", " < ".join(orden_topologico(plan)))
