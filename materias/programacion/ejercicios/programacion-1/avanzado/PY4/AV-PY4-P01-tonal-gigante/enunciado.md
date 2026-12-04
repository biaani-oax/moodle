# AV-PY4-P01 · Tonal gigante

**Pista avanzada · estilo OMI/omegaUp (entrada y salida estándar)**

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
- En C++, `int` llega a ~2.1 × 10⁹: con `d` hasta 10¹⁸ hay que usar `long long`. En Python no pasa.
- Leer rápido: en C++, `ios::sync_with_stdio(false); cin.tie(nullptr);`.

Verifica: `python materias/programacion/scripts/verificar.py <esta carpeta> --ref` (o `--alumno` con tu `alumno.py` / `alumno.cpp`).
