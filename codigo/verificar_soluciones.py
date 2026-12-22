"""Comprueba con código las respuestas numéricas y los contraejemplos del libro.

Uso:  python verificar_soluciones.py     (sólo biblioteca estándar)
Cada línea es una afirmación del solucionario; el programa termina con error si
alguna falla."""
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt, log2

import io
from contextlib import redirect_stdout

with redirect_stdout(io.StringIO()):         # los módulos imprimen sus ejemplos
    from cap02_validez import contraejemplo
    from cap05_conjuntos import potencia, subconjuntos, U
    from cap06_relaciones import compone, propiedades, warshall
    from cap11_grafos import grafo, isomorfismo
    from cap12_arboles import dijkstra, kruskal
    from cap13_grupos import es_grupo, orden, subgrupos
    from cap14_campos import inverso, mcd_ext, por_gf8

errores = 0
def ok(clave, condicion):
    global errores
    if not condicion:
        errores += 1
    print(f"{clave:22s} {'bien' if condicion else '*** FALLA ***'}")

B = [False, True]
si = lambda p, q: (not p) or q
todas = lambda f, n: all(f(*v) for v in product(B, repeat=n))
alguna = lambda f, n: any(f(*v) for v in product(B, repeat=n))
primo = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

# ---- Capítulo 1
ok("1.5", todas(lambda p, q: si(p and q, p), 2)
   and not alguna(lambda p, q: (not p and q) and (p or not q), 2)
   and alguna(lambda p, q: si(si(p, q), p and q), 2) and not todas(lambda p, q: si(si(p, q), p and q), 2))
ok("1.6", not todas(lambda p, q, r: si(p and q, r) == si(si(p, q), r), 3)
   and todas(lambda p, q: (p == q) == ((not (p and not q)) and (not (q and not p))), 2))
ok("1.8 1.9", todas(lambda p, q: ((not si(p, q)) or (p and q)) == p, 2)
   and todas(lambda p, q: (p and (q or not p)) == (p and q), 2)
   and todas(lambda p, q: (p or (q and not p)) == (p or q), 2))
ok("1.10", todas(lambda p, q, r: (si(p, q) and r) == (((not p) and r) or (q and r)), 3))
nand = lambda p, q: not (p and q)
ok("1.11", todas(lambda p, q: nand(nand(p, q), nand(p, q)) == (p and q)
                 and nand(nand(p, p), nand(q, q)) == (p or q), 2))
def fnd(f, nombres):
    return " o ".join("(" + " y ".join(n if x else "no " + n for n, x in zip(nombres, v)) + ")"
                      for v in product(B, repeat=len(nombres)) if f(*v))
ok("1.12", fnd(lambda p, q: p != q, "pq") == "(no p y q) o (p y no q)")
ok("1.13", all(a + b + k == 2 * ((a & b) | (k & (a ^ b))) + (a ^ b ^ k)
               for a, b, k in product([0, 1], repeat=3)))
# ---- Capítulo 2
ok("2.3", contraejemplo([lambda v: not v["A"] or not v["C"] or v["B"], lambda v: si(v["B"], v["D"]),
                         lambda v: not si(v["C"], v["D"])], lambda v: not v["A"], "ABCD") is None)
ok("2.4", contraejemplo([lambda v: not (not v["D"] or not (v["B"] or not v["A"])),
                         lambda v: si(v["B"], v["A"]) or not v["D"]], lambda v: v["A"], "ABD")
   == {"A": 0, "B": 0, "D": 1})
P6 = [lambda v: si(v["A"], not v["B"]), lambda v: not v["B"] or v["C"],
      lambda v: (v["B"] and v["D"]) or (v["B"] and v["E"]),
      lambda v: si(v["B"], si(v["D"] and v["C"], v["A"]))]
ok("2.6", contraejemplo(P6, lambda v: not v["E"], "ABCDE") == {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1}
   and contraejemplo(P6, lambda v: v["E"], "ABCDE") is None)
ok("2.12", all(not primo(n + 1) for n in range(3, 5000) if primo(n)))
ok("2.17", next(n for n in range(100) if not primo(n*n + n + 41)) == 40)
ok("n^2-n+17", [n for n in range(1, 18) if not primo(n*n - n + 17)] == [17])
# ---- Capítulo 3
D = range(1, 11)
ok("3.10", all(any(primo(x + y) for y in D) for x in D)
   and not any(all(primo(x + y) for x in D) for y in D)
   and all(primo(x + y) for y, xs in {1: [1, 2, 4, 6, 10], 2: [3, 5, 9], 4: [7], 3: [8]}.items() for x in xs))
# ---- Capítulo 4
f = [0, 1]
while len(f) < 60: f.append(f[-1] + f[-2])
ok("4.6", all(sum(f[1:n + 1]) == f[n + 2] - 1 for n in range(1, 50)))
ok("4.7", all(any(4*a + 5*b == n for a in range(60) for b in range(60)) for n in range(12, 200)))
def llamadas(a, b): return 1 if b == 0 else 1 + llamadas(b, a % b)
ok("4.11", [llamadas(f[n + 1], f[n]) for n in (5, 10, 20)] == [5, 10, 20])
# ---- Capítulo 5: todas las ternas de subconjuntos de {0,1,2}
def vale(g, k): return all(g(*t) for t in product(subconjuntos, repeat=k))
X = lambda A, C: set(product(A, C))
ok("5.1", (lambda V, A, C, E: (A & C, A - C, V - (A | C), A ^ C, (A & (V - C)) | E)
   == ({2, 4}, {1, 3, 5}, {7, 9, 10}, {1, 3, 5, 6, 8}, {1, 3, 5, 6, 7}))(
       set(range(1, 11)), {1, 2, 3, 4, 5}, {2, 4, 6, 8}, {5, 6, 7}))
ok("5.4 falsa", not vale(lambda A, C, E: X(A, C | E) == X(A | C, A | E), 3))
ok("5.5", vale(lambda A, C, E: X(A, C & E) == X(A, C) & X(A, E), 3))
ok("5.6", vale(lambda A, C, E: si(A <= C and C <= U - E, not (A & E)), 3))
ok("5.7 5.8", vale(lambda A, C, E: A | (A & C) == A and (A - C) | (E - C) == (A | E) - C, 3))
ok("5.9 falsa", not vale(lambda A, C: (U - A) | (U - C) <= U - (A | C), 2))
ok("5.10", vale(lambda A, C, E: (A - E) & (C - E) == (A & C) - E, 3))
ok("5.11 5.12", vale(lambda A, C, E: si(E <= C - A, not (A & E)) and (A - C) - (C - E) == A - C, 3))
ok("5.13 falsa, >= sí", not vale(lambda A, C, E: potencia((A | C) - E) == potencia(A - E) | potencia(C - E), 3)
   and vale(lambda A, C, E: potencia((A | C) - E) >= potencia(A - E) | potencia(C - E), 3))
ok("5.14 siempre falsa", vale(lambda A, C: potencia(A - (A & C)) != potencia(A) - potencia(C), 2))
ok("5.16 5.17", vale(lambda A, C: (A - C == C - A) == (A == C) and A ^ (A ^ C) == C, 2))
# ---- Capítulo 6
R, S = {(1, 1), (1, 2), (2, 3)}, {(1, 3), (2, 1), (3, 3)}
ok("6.3", compone(S, R) == {(1, 1), (1, 3), (2, 3)} and compone(R, S) == {(2, 1), (2, 2)})
ok("6.1", [k for k, v in propiedades({(a, b) for a in range(1, 5) for b in range(1, 5) if a < b}, range(1, 5)).items() if v]
   == ["irreflexiva", "asimétrica", "antisimétrica", "transitiva"])
M = [[0]*4 for _ in range(4)]
for a, b in [(1, 2), (2, 3), (3, 1), (4, 3)]: M[a-1][b-1] = 1
ok("6.10", warshall(M) == [[1, 1, 1, 0]] * 4)
pares = list(product(range(3), repeat=2))
ok("6.12", sum(propiedades({p for p, b in zip(pares, bits) if b}, range(3))["transitiva"]
               for bits in product(B, repeat=9)) == 171)
# ---- Capítulo 7
ok("7.5", (2026*2027 % 5, pow(7, 100, 10), pow(3, 20, 7)) == (2, 1, 2))
E8 = [2, 3, 4, 5, 6, 8, 12, 24]
ok("7.8", [a for a in E8 if not any(b != a and b % a == 0 for b in E8)] == [5, 24]
   and [a for a in E8 if not any(b != a and a % b == 0 for b in E8)] == [2, 3, 5]
   and max(len(c) for r in range(1, 9) for c in combinations(E8, r)
           if all(y % x == 0 for x, y in combinations(c, 2))) == 4)
control = lambda d: (10 - sum(int(x) * w % 10 for x, w in zip(d, [3, 7, 1]*6)) % 10) % 10
base = "00000000000000123"; clabe = base + str(control(base))
valida = lambda c: control(c[:17]) == int(c[17])
ok("7.12 y CLABE", control(base) == 2 and sum(valida(clabe[:i] + str(d) + clabe[i+1:])
   for i in range(18) for d in range(10)) == 18)      # sólo el propio código, 18 veces
# ---- Capítulo 8
g = lambda x: (x + 2) / (x*x + 5)
v = [g(x / 1000) for x in range(-20000, 20001)]
ok("8.3", abs(max(v) - .5) < 1e-6 and abs(min(v) + .1) < 1e-6)
par = lambda m, n: (m + n) * (m + n + 1) // 2 + n
def despar(z):
    w = (isqrt(8*z + 1) - 1) // 2; n = z - w * (w + 1) // 2
    return w - n, n
ok("8.14", all(par(*despar(z)) == z for z in range(10000)))
# ---- Capítulo 9
ok("9.1", 26**3 * 10**4 == 175760000 and 26*25*24*10*9*8*7 == 78624000)
ok("9.2", sum(1 for x in range(256) if x >= 128 or x % 4 == 0) == 160 and comb(8, 3) == 56)
ok("9.3", sum(1 for p in permutations(range(6)) if abs(p[0] - p[1]) == 1) == 240)
ok("9.4", factorial(11) // (2 * 6 * 2) == 1663200 and Counter("MATEMATICAS")["A"] == 3)
ok("9.5", sum(1 for x in range(13) for y in range(13 - x)) == 91
   and sum(1 for x in range(1, 13) for y in range(2, 13) if 12 - x - y >= 3) == 28)
ok("9.6", sum(1 for h in product(range(3), repeat=4) if len(set(h)) == 3) == 36)
ok("9.7", comb(8, 5) * 2**5 * (-3)**3 == -48384)
ok("9.12", sum(1 for n in range(1, 10**6 + 1) if n % 2 and n % 3 and n % 5 and n % 7) == 228571)
ok("ej. contraseñas", 36**4 - 26**4 == 1222640 and 4*10*36**3 == 1866240)
ok("ej. comités", (comb(12, 4), comb(5, 2)*comb(7, 2), comb(12, 4)-comb(7, 4), 495*12) == (495, 210, 460, 5940))
ok("ej. CASAS", len(set(permutations("CASAS"))) == 30)
# ---- Capítulo 10
def rec(paso, ini, n):
    t = list(ini)
    while len(t) < n: t.append(paso(t, len(t)))
    return t
ok("10.1", all(sum(Fr(1, k*(k+1)) for k in range(1, n+1)) == Fr(n, n+1) for n in range(1, 40)))
ok("10.2", rec(lambda t, k: 3*t[-1] + 2**k, [1], 15) == [3**(k+1) - 2**(k+1) for k in range(15)])
ok("10.3", rec(lambda t, n: t[-1] + n*n, [0], 30) == [n*(n+1)*(2*n+1)//6 for n in range(30)])
ok("10.4", rec(lambda t, n: 5*t[-1] - 7*t[-2] + 3*t[-3], [1, 2, 3], 15) == [n + 1 for n in range(15)])
ok("10.5", rec(lambda t, n: 5*t[-1] - 6*t[-2], [1, 4], 15) == [2*3**n - 2**n for n in range(15)])
ok("10.6", rec(lambda t, n: 4*t[-1] - 4*t[-2], [1, 6], 15) == [(1 + 2*n)*2**n for n in range(15)])
ok("10.7", rec(lambda t, n: 3*t[-1] + 2**n, [1], 15) == [3**(n+1) - 2**(n+1) for n in range(15)])
ok("ej. no homogénea", rec(lambda t, n: 2*t[-1] + n, [0], 15) == [2**(n+1) - n - 2 for n in range(15)])
ok("10.8", all(sum("11" not in f"{x:0{n}b}" for x in range(2**n)) == f[n + 2] for n in range(1, 14)))
@lru_cache(None)
def sumas(n): return 0 if n <= 2 else sumas(n-1) + sumas(n-2) + 1
ok("10.12", sumas(25) == f[25] - 1 == 75024)
# ---- Capítulo 11
pet = grafo([(i, (i+1) % 5) for i in range(5)] + [(i, i+5) for i in range(5)]
            + [(5+i, 5+(i+2) % 5) for i in range(5)])
otro = grafo([tuple(e) for e in "LA AB BR RC CD DL zp zq zr pB pD qA qC rL rR".split()])
h = {0: "z", 1: "p", 2: "B", 3: "A", 4: "q", 5: "r", 6: "D", 7: "R", 8: "L", 9: "C"}
ok("11.3", all({h[u] for u in pet[w]} == otro[h[w]] for w in pet) and len(set(h.values())) == 10)
def hamiltonianos(G):
    V = sorted(G); s = V[0]
    return sum(1 for p in permutations(V[1:]) if all(b in G[a] for a, b in zip((s,)+p, p+(s,)))) // 2
K = lambda n: grafo(list(combinations(range(n), 2)))
ok("11.4", [hamiltonianos(K(n)) for n in range(3, 8)] == [factorial(n-1)//2 for n in range(3, 8)])
def con_arista(n):              # ciclos hamiltonianos de K_n que usan la arista 01
    return sum(1 for p in permutations(range(1, n)) if 1 in (p[0], p[-1])) // 2
ok("11.4 arista fija", [con_arista(n) for n in range(4, 8)] == [factorial(n-2) for n in range(4, 8)])
bip = lambda m, n: grafo([(f"a{i}", f"b{j}") for i in range(m) for j in range(n)])
ok("ej. K_mn", all((hamiltonianos(bip(m, n)) > 0) == (m == n) for m in range(2, 5) for n in range(2, 5)))
# ---- Capítulo 12
kk = grafo([tuple(map(int, e)) for e in "12 23 34 45 56 61 13 15 26 24 36 35".split()])
ok("12.2b", all(b in kk[a] or {a, b} == {2, 5} for a, b in combinations([1, 2, 3, 5, 6], 2))
   and 4 in kk[2] and 4 in kk[5])
ar = [("a","b",4),("a","c",2),("b","c",1),("b","d",5),("c","d",8),("c","e",10),("d","e",2),("d","f",6),("e","f",3)]
GG = {}
for a, b, w in ar: GG.setdefault(a, {})[b] = w; GG.setdefault(b, {})[a] = w
ok("12.7", sum(w for *_, w in kruskal(GG, ar)) == 13 and dijkstra(GG, "a")[0]["f"] == 13)
def crom(G):
    V = sorted(G)
    return next(k for k in range(1, 9) if any(all(c[i] != c[V.index(u)] for i, w in enumerate(V) for u in G[w])
                                              for c in product(range(k), repeat=len(V))))
rueda = lambda n: grafo([(i, (i+1) % n) for i in range(n)] + [(i, n) for i in range(n)])
ok("12.11", [crom(rueda(5)), crom(rueda(6)), crom(bip(3, 3)), crom(pet)] == [4, 3, 2, 3])
ok("ej. horario", crom(grafo(["AB", "AC", "BC", "BD", "CD", "DE", "EF"])) == 3)
# ---- Capítulo 13
mas, por = (lambda n: lambda a, b: (a+b) % n), (lambda n: lambda a, b: a*b % n)
ok("13.3", es_grupo(range(7), por(7)) == "sin inverso: [0]" and es_grupo(range(1, 7), por(7)) == "es grupo")
ok("13.6", sorted(map(len, subgrupos(range(12), mas(12), 0))) == [1, 2, 3, 4, 6, 12]
   and subgrupos(range(8), mas(8), 0)[1:-1] == [(0, 4), (0, 2, 4, 6)])
ok("13.7", [a for a in range(12) if gcd(a, 12) == 1] == [1, 5, 7, 11])
def ciclo(c, n=5): 
    p = list(range(n + 1))
    for a, b in zip(c, c[1:] + c[:1]): p[a] = b
    return tuple(p)
comp = lambda s, t: tuple(s[x] for x in t)
s, t = ciclo([1, 2, 3]), ciclo([3, 4, 5])
ok("13.8", comp(s, t) == ciclo([1, 2, 3, 4, 5]) and comp(t, s) == ciclo([1, 2, 4, 5, 3])
   and comp(s, ciclo([1, 3, 2])) == tuple(range(6)))
sg, ta = (0, 2, 4, 1, 3), (0, 4, 2, 1, 3)
ok("ej. permutaciones", comp(sg, ta)[1:] == (3, 4, 2, 1) and comp(ta, sg)[1:] == (2, 3, 4, 1) and sg == ciclo([1, 2, 4, 3], 4))
ok("13.12", [pow(2, 1000, n) for n in (7, 11, 77)] == [2, 1, 23])
def isogrupos(G, opG, H, opH):
    return any(all(m[opG(a, b)] == opH(m[a], m[b]) for a in G for b in G)
               for p in permutations(H) for m in [dict(zip(G, p))])
Z23 = list(product(range(2), range(3)))
ok("13.14", isogrupos(Z23, lambda x, y: ((x[0]+y[0]) % 2, (x[1]+y[1]) % 3), range(6), mas(6))
   and not isogrupos([1, 3, 5, 7], por(8), range(4), mas(4)))
# A4 no tiene subgrupo de orden 6
par4 = [p for p in permutations(range(4)) if sum(p[i] > p[j] for i, j in combinations(range(4), 2)) % 2 == 0]
ok("A4 sin orden 6", 6 not in map(len, subgrupos(par4, comp, (0, 1, 2, 3))))
# ---- Capítulo 14
ok("14.2", {a: inverso(a, 10) for a in (1, 3, 7, 9)} == {1: 1, 3: 7, 7: 3, 9: 9})
ok("14.3", mcd_ext(252, 198)[0] == 18 == 4*252 - 5*198)
ok("14.4", [[x for x in range(n) if a*x % n == b] for a, b, n in ((7, 3, 26), (6, 4, 10), (6, 3, 10))] == [[19], [4, 9], []])
ok("ej. inverso", 17*38 % 43 == 1 and 17*18 % 43 == 5)
ok("14.9", por_gf8(0b111, 0b101) == 0b110 and por_gf8(0b010, 0b101) == 1 and por_gf8(0b101, 0b011) == 0b100)
ok("14.11", (pow(8, 3, 55), pow(17, 27, 55), 3*27 % 40) == (17, 8, 1))
ok("ej. RSA", (pow(65, 17, 3233), pow(2790, 2753, 3233), 17*2753 % 3120) == (2790, 65, 1))

print("\nTodo correcto" if not errores else f"\n{errores} respuestas con error")
raise SystemExit(bool(errores))
