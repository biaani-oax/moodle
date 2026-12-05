# PY4-R05 · Año bisiesto

**Contexto:** Ciencia: calendario gregoriano (regla real, 1582)

Escribe `es_bisiesto(anio)` que regresa `True` o `False`. Regla gregoriana: es bisiesto si es múltiplo de 4, **excepto** los múltiplos de 100, **salvo** que también sean múltiplos de 400.

```
es_bisiesto(2024) → True
es_bisiesto(1900) → False
es_bisiesto(2000) → True
es_bisiesto(2026) → False
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R05-bisiesto
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** Prueba primero 1900 y 2000: son las trampas.
