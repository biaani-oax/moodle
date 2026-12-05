"""PY4-R05 · Año bisiesto: solución de referencia (no se entrega al alumno)."""


def es_bisiesto(anio):
    return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)
