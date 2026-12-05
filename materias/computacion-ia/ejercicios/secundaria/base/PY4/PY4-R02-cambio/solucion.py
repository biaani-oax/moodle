"""PY4-R02 · ¿Me alcanza?: solución de referencia (no se entrega al alumno)."""


def cambio(pago, total):
    if pago < total:
        return None
    return pago - total
