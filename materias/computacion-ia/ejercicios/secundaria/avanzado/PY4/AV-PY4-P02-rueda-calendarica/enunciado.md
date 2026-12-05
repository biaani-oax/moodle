# AV-PY4-P02 · Rueda calendárica

**Pista avanzada · estilo concurso, en Python**

En Mesoamérica corrían a la vez una cuenta de 260 días (*tonalpohualli*) y otra de 365 (*xiuhpohualli*). La misma combinación de las dos fechas volvía cada 18 980 días: 52 años de 365 días, la «atadura de años».

Generalízalo: dos ruedas de `a` y `b` días empiezan juntas. ¿Cuántos días pasan hasta que vuelven a coincidir?

## Entrada
Una línea con dos enteros `a` y `b` (1 ≤ a, b ≤ 10⁹).

## Salida
Un entero: el mínimo común múltiplo de `a` y `b`.

## Ejemplo
```
Entrada        Salida
260 365        18980
```

## Qué se aprende
- Escribir **tu propia** función `mcd(a, b)` con el algoritmo de Euclides (≈ 300 a. C.), y usarla dentro de `mcm(a, b)`.
- Funciones que llaman a funciones, y recursión: `mcd(a, b) = mcd(b, a % b)`.
- Sin `math.gcd` ni `math.lcm`: el chiste es escribir la función tú.
- Divide antes de multiplicar (`a // mcd(a, b) * b`): da lo mismo en Python, pero es el hábito que evita errores en otros lenguajes y con números de punto flotante.
