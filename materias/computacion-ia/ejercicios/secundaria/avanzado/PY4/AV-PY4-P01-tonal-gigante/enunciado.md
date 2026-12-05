# AV-PY4-P01 · Tonal gigante

**Pista avanzada · estilo concurso, en Python (entrada y salida estándar, como en omegaUp)**

El *tonalpohualli* mexica combina un número del 1 al 13 con uno de 20 signos (Cipactli = 1, …, Xóchitl = 20). El día 1 es «1 Cipactli» y cada día avanzan los dos a la vez.

Un arqueólogo de ciencia ficción quiere saber la fecha tonal de días **muy** lejanos.

## Entrada
- Primera línea: `T`, el número de preguntas (1 ≤ T ≤ 10⁴).
- Cada una de las siguientes `T` líneas: un entero `d` (1 ≤ d ≤ 10¹⁸).

## Salida
Para cada `d`, una línea con dos enteros: el número (1–13) y el número de signo (1–20).

## Ejemplo
```
Entrada        Salida
4
1              1 1
14             1 14
21             8 1
261            1 1
```

## Qué se aprende
- Escribir **una función** `fecha(d)` y llamarla `T` veces.
- Los enteros de Python no se desbordan: 10¹⁸ cabe sin problema.
- Leer rápido: con 10⁴ líneas, `input()` en un ciclo es lento; lee todo de una vez con `sys.stdin.read().split()` y escribe una sola vez con `"\n".join(...)`.

Verifica: `python materias/computacion-ia/scripts/verificar.py <esta carpeta> --ref` (o `--alumno` con tu `alumno.py`).
