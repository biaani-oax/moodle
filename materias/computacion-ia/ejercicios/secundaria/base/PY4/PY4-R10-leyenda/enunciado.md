# PY4-R10 · El sapo y la cuesta

**Contexto:** Mitos y leyendas: problema de lógica (narrativa ficticia)

Un sapo quiere subir una cuesta de `altura` metros. Cada día sube `sube` metros y cada noche resbala `baja` metros (`sube > baja`). Escribe `dias_para_salir(altura, sube, baja)` que regresa en qué día sale. ¡Ojo! El día que llega arriba ya no resbala.

```
dias_para_salir(10, 3, 1) → 5
dias_para_salir(3, 5, 1)  → 1
dias_para_salir(6, 3, 2)  → 4
```

**Cómo trabajar**
1. Abre `alumno.py` y escribe tu función (no cambies su nombre ni sus parámetros).
2. Verifica desde la carpeta `PY4`:
   ```
   python -m pytest PY4-R10-leyenda
   ```
3. Verde = listo. Rojo = lee el mensaje: dice qué entrada falló y qué esperaba.

**Pista:** Simula día por día con `while`. Comprueba si ya salió **antes** de resbalar.
