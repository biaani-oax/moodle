"""PY4-R08 · Maratón de series: solución de referencia (no se entrega al alumno)."""


def duracion(capitulos, minutos):
    total = capitulos * minutos
    h = total // 60
    m = total % 60
    return f"{h} h {m:02d} min"
