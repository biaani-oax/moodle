# PY4-R07 · La cuenta de los días mexica

**Contexto:** Historia: el tonalpohualli, 260 días = 13 números × 20 signos

El tonalpohualli combinaba un número del 1 al 13 con uno de 20 signos; los dos avanzan juntos cada día. El día 1 es “1 Cipactli”. Escribe `fecha_tonal(dia)` que regresa una tupla `(numero, signo)` para el día `dia` (1, 2, 3, …), con la lista `SIGNOS` que ya viene en el archivo.

```
fecha_tonal(1)   → (1, 'Cipactli')
fecha_tonal(14)  → (1, 'Océlotl')
fecha_tonal(21)  → (8, 'Cipactli')
fecha_tonal(261) → (1, 'Cipactli')
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R07-tonalpohualli
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** Si empiezas a contar en 0, `% 13` da 0..12; súmale 1 al final.
