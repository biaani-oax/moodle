# PY4-R08 · Maratón de series

**Contexto:** Streaming (datos ficticios)

Escribe `duracion(capitulos, minutos)` que regresa un **texto** con las horas y minutos totales, con este formato exacto: `"5 h 05 min"` (los minutos siempre con dos cifras). Usa un f-string: `f"{h} h {m:02d} min"`.

```
duracion(10, 23) → '3 h 50 min'
duracion(7, 45)  → '5 h 15 min'
duracion(1, 5)   → '0 h 05 min'
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R08-maraton
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** `:02d` rellena con un cero a la izquierda: 5 → 05.
