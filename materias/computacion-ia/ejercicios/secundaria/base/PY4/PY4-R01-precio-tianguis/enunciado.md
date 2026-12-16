# PY4-R01 · Precio en el tianguis

**Contexto:** Mercado y tianguis (precios ficticios)

Escribe la función `precio_total(kilos, precio_kilo)` que **regresa** (con `return`, no con `print`) cuánto pagas. Redondea a 2 decimales con `round`.

```
precio_total(2, 30)      → 60
precio_total(1.5, 42)    → 63.0
precio_total(0.25, 18.5) → 4.62
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R01-precio-tianguis
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** Si la prueba dice `None`, te faltó el `return`.
