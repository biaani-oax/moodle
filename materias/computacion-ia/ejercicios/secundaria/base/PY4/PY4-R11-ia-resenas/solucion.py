"""PY4-R11 · Reseñas con IA: solución de referencia (no se entrega al alumno)."""


def opinion(texto, modelo):
    resultado = modelo(texto)[0]
    if resultado["score"] < 0.6:
        return "no sé"
    if resultado["label"] == "POS":
        return "positiva"
    if resultado["label"] == "NEG":
        return "negativa"
    return "no sé"
