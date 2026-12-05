"""PY4-R03 · Cambio con monedas: solución de referencia (no se entrega al alumno)."""


def monedas(cantidad):
    resultado = []
    for valor in (10, 5, 2, 1):
        resultado.append(cantidad // valor)
        cantidad = cantidad % valor
    return resultado
