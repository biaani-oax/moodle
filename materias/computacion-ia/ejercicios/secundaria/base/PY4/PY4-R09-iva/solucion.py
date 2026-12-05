"""PY4-R09 · Ticket con IVA: solución de referencia (no se entrega al alumno)."""


def con_iva(precio):
    return round(precio * 1.16, 2)


def ticket(precios):
    total = 0
    for p in precios:
        total += con_iva(p)
    return round(total, 2)
