"""Aritmética modular, campo de 8 elementos y RSA con números pequeños."""
def mcd_ext(a, b):
    """Devuelve (d, s, t) con d = mcd(a, b) = s*a + t*b."""
    if b == 0:
        return a, 1, 0
    d, s, t = mcd_ext(b, a % b)
    return d, t, s - (a // b) * t

def inverso(a, n):
    d, s, _ = mcd_ext(a, n)
    if d != 1:
        raise ValueError(f"{a} no tiene inverso módulo {n}")
    return s % n

print("mcd(240, 46) con Bézout:", mcd_ext(240, 46))
print("Inverso de 17 módulo 43:", inverso(17, 43))
print("Divisores de cero en Z_12:",
      [a for a in range(1, 12) if any(a * b % 12 == 0 for b in range(1, 12))])
print("Inversibles en Z_12:      ", [a for a in range(12) if mcd_ext(a, 12)[0] == 1])

def por_gf8(a, b, modulo=0b1011):       # x^3 + x + 1; los bits son coeficientes
    r = 0
    while b:
        if b & 1:
            r ^= a                      # sumar en Z_2 es XOR
        a <<= 1
        if a & 0b1000:
            a ^= modulo                 # reducir con x^3 = x + 1
        b >>= 1
    return r

x, potencias = 1, []
for _ in range(7):
    potencias.append(f"{x:03b}")
    x = por_gf8(x, 0b010)
print("Potencias de x en GF(8):", potencias)

p, q, e = 61, 53, 17                    # RSA de juguete: nunca usar en serio
n, fi = p * q, (p - 1) * (q - 1)
d = inverso(e, fi)
m = 65
c = pow(m, e, n)
print(f"RSA: n = {n}, fi = {fi}, d = {d}; {m} -> {c} -> {pow(c, d, n)}")
