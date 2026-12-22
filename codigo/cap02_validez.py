"""Decide si un razonamiento es válido; si no lo es, da un contraejemplo."""
from itertools import product

si = lambda p, q: (not p) or q

def contraejemplo(premisas, conclusion, nombres):
    """Interpretación con premisas verdaderas y conclusión falsa, o None."""
    for valores in product([True, False], repeat=len(nombres)):
        v = dict(zip(nombres, valores))
        if all(p(v) for p in premisas) and not conclusion(v):
            return {k: int(x) for k, x in v.items()}
    return None

def informe(titulo, premisas, conclusion, nombres):
    c = contraejemplo(premisas, conclusion, nombres)
    print(f"{titulo}: {'VÁLIDO' if c is None else 'NO válido; falla en ' + str(c)}")

informe("Modus tollens",
        [lambda v: si(v["p"], v["q"]), lambda v: not v["q"]],
        lambda v: not v["p"], "pq")

informe("Afirmar el consecuente",
        [lambda v: si(v["p"], v["q"]), lambda v: v["q"]],
        lambda v: v["p"], "pq")

informe("Razonamiento del ejemplo",
        [lambda v: si(not v["g"], not v["h"]),
         lambda v: (not v["k"]) or v["h"],
         lambda v: not v["g"]],
        lambda v: not v["k"], "ghk")

informe("Tarea, problema 11",
        [lambda v: (not v["p"]) or v["t"],
         lambda v: (v["r"] and v["t"]) == v["p"],
         lambda v: si(v["q"], v["r"]),
         lambda v: si(not v["r"], v["q"])],
        lambda v: not v["p"], "pqrt")
