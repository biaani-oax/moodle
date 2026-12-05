# PY4-R11 · Reseñas con IA (reto puente a IA)

**Contexto:** streaming y videojuegos. Un modelo de Hugging Face lee reseñas y dice si son positivas o negativas.

Un modelo de clasificación de texto (por ejemplo, `pipeline("text-classification")` de la biblioteca `transformers`) se usa como una **función**: le das un texto y regresa una lista como esta:

```
[{"label": "POS", "score": 0.97}]
```

Escribe `opinion(texto, modelo)` que **recibe el modelo como parámetro**, lo llama con el texto y regresa:
- `"positiva"` si la etiqueta es `"POS"`,
- `"negativa"` si es `"NEG"`,
- `"no sé"` si es otra etiqueta **o** si el `score` es menor que `0.6` (el modelo no está seguro).

```
opinion("¡Qué juegazo!", modelo)      → "positiva"   (si el modelo dice POS 0.97)
opinion("Se traba cada rato", modelo) → "negativa"   (si dice NEG 0.88)
opinion("Está ok", modelo)            → "no sé"      (si dice NEU 0.70, o POS 0.55)
```

**¿Por qué el modelo entra como parámetro?** Así las pruebas usan un **modelo de mentiras** que siempre contesta lo mismo, y tu código se califica igual en cualquier computadora, sin internet y sin GPU. En clase lo conectas al modelo real con `demo.py`.

**Cómo trabajar**
1. Escribe tu función en `alumno.py`.
2. Verifica desde la carpeta `PY4`: `python -m pytest PY4-R11-ia-resenas`
3. Ya en verde, prueba con el modelo de verdad: `python demo.py` (descarga el modelo la primera vez).

**Pista:** `resultado = modelo(texto)[0]` te da el diccionario; `resultado["label"]` y `resultado["score"]` sus partes.
