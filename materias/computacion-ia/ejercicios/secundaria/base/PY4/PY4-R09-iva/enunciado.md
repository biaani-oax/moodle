# PY4-R09 · Ticket con IVA

**Contexto:** Mercado: IVA general de 16 % (Ley del IVA, art. 1)

Escribe `con_iva(precio)` que regresa el precio más 16 %, redondeado a 2 decimales. Después escribe `ticket(precios)` que recibe una lista de precios **sin** IVA y regresa el total **con** IVA usando `con_iva` (una función que llama a otra).

```
con_iva(100)           → 116.0
con_iva(12.5)          → 14.5
ticket([100, 12.5])    → 130.5
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R09-iva
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** Primero haz que pase `con_iva`; `ticket` es un ciclo que la usa.
