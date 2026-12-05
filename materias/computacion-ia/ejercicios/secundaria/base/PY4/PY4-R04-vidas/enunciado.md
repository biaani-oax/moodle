# PY4-R04 · Vidas del videojuego

**Contexto:** Juegos y videojuegos (reglas ficticias)

Escribe `vidas_finales(vidas, golpes, curas, maximo=3)`. Cada golpe quita una vida y cada cura da una. Nunca baja de 0 ni pasa de `maximo`. El parámetro `maximo` vale 3 si no te lo dan (**parámetro con valor por defecto**).

```
vidas_finales(3, 1, 0)            → 2
vidas_finales(1, 5, 0)            → 0
vidas_finales(2, 0, 4)            → 3
vidas_finales(2, 0, 4, maximo=5)  → 5
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R04-vidas
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** `min(total, maximo)` pone el techo y `max(0, ...)` pone el piso.
