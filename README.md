# Matemáticas Discretas para la Computación

**Descarga el libro en PDF:** [`pdf/Matematicas_Discretas_para_la_Computacion.pdf`](pdf/Matematicas_Discretas_para_la_Computacion.pdf)

*Lógica, estructuras, grafos y álgebra con Python.* Manual del alumno
Dr. Daniel Jiménez Alcantar · Versión 0.2 (diciembre de 2026)

## Contenido

| Parte | Capítulos |
|---|---|
| I. Lógica y demostración | 1. Lógica de proposiciones · 2. Inferencia y métodos de demostración · 3. Predicados y cuantificadores · 4. Inducción y recursión |
| II. Estructuras básicas | 5. Conjuntos · 6. Relaciones · 7. Equivalencia y orden · 8. Funciones y cardinalidad |
| III. Conteo y recurrencias | 9. Conteo · 10. Recurrencias y crecimiento de funciones |
| IV. Grafos | 11. Grafos · 12. Árboles, planaridad y coloración |
| V. Estructuras algebraicas | 13. Teoría de grupos · 14. Anillos, campos y criptografía |
| Apéndices | A. Solucionario · B. Plan de clases de 16 semanas · C. Notación |

Cada capítulo tiene objetivos, ejemplos resueltos a mano, un programa en Python con su salida, una
actividad de clase, un resumen y ejercicios. Son 182 ejercicios, todos con solución.

## Estructura

```
main.tex        documento principal
estilo/         paquete de estilo
frontmatter/    portada y prefacio
capitulos/      un archivo por capítulo
soluciones/     solucionario
apendices/      plan de clases, notación y bibliografía
codigo/         programas de cada capítulo; salidas/ guarda lo que imprimen
pdf/            versión compilada
```

## Ejecutar los programas

Sólo requieren Python 3.8 o posterior, sin bibliotecas adicionales.

```bash
cd codigo
python cap01_tablas.py
python verificar_soluciones.py   # comprueba las respuestas numéricas del solucionario
```

## Compilar

Requiere TeX Live con `babel-spanish`.

```bash
latexmk -pdf main.tex
```

## Fuentes

La selección de temas parte de los apuntes del Curso de Matemática Discreta de Germán Téllez Castillo
(CIC-IPN) y de las diapositivas de teoría de grupos de Francisco Rodríguez. Los ejercicios [T] provienen
de hojas de tarea de 2010 a 2012. Referencias completas en la bibliografía del libro.

## Licencia

Por definir.
