# PY4-R03 · Cambio con monedas

**Contexto:** Mercado y tianguis (monedas mexicanas de 10, 5, 2 y 1 peso, Banxico)

Escribe `monedas(cantidad)` que regresa una **lista** `[de10, de5, de2, de1]` con el número de monedas para dar ese cambio usando siempre la moneda más grande posible.

```
monedas(37) → [3, 1, 1, 0]
monedas(8)  → [0, 1, 1, 1]
monedas(0)  → [0, 0, 0, 0]
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R03-monedas
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** `37 // 10` es 3 y `37 % 10` es 7.
