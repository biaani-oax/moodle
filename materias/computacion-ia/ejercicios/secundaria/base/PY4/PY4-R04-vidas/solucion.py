"""PY4-R04 · Vidas del videojuego: solución de referencia (no se entrega al alumno)."""


def vidas_finales(vidas, golpes, curas, maximo=3):
    total = vidas - golpes + curas
    return max(0, min(total, maximo))
