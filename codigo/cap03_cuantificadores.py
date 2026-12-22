"""Cuantificadores sobre dominios finitos: all es 'para todo', any es 'existe'."""
gente = ["Ana", "Beto", "Caro"]
ama = {("Ana", "Beto"), ("Beto", "Beto"), ("Caro", "Ana"), ("Ana", "Caro")}
A = lambda x, y: (x, y) in ama

print("Alguien ama a todos:       ", any(all(A(x, y) for y in gente) for x in gente))
print("Todos son amados por alguien:", all(any(A(x, y) for x in gente) for y in gente))
print("Todos aman a alguien:      ", all(any(A(x, y) for y in gente) for x in gente))
print("Alguien ama a alguien:     ", any(A(x, y) for x in gente for y in gente))

# La negación de 'para todo x, P(x)' es 'existe x con no P(x)'
dominio = range(1, 31)
primo = lambda n: n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))
todos = all(n % 2 == 1 for n in dominio if primo(n))
testigo = next(n for n in dominio if primo(n) and n % 2 == 0)
print("¿Todo primo hasta 30 es impar?", todos, "| contraejemplo:", testigo)

# Sobre un dominio vacío, 'para todo' es verdadero y 'existe' es falso
print("Dominio vacío:", all(n > 100 for n in []), any(n > 100 for n in []))
