# PY4-R06 · Celsius y Fahrenheit

**Contexto:** Ciencia y descubrimientos (escala de Fahrenheit, 1724)

Escribe dos funciones: `c_a_f(c)` usa F = C × 9/5 + 32, y `f_a_c(f)` hace el camino de regreso. Las dos regresan el número sin redondear.

```
c_a_f(100) → 212.0
c_a_f(-40) → -40.0
f_a_c(32)  → 0.0
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R06-temperatura
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** Una función puede usar el resultado de otra: `f_a_c(c_a_f(20))` debe dar 20.
