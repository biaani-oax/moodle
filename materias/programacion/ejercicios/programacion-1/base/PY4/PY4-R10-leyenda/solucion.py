"""PY4-R10 · El sapo y la cuesta: solución de referencia (no se entrega al alumno)."""


def dias_para_salir(altura, sube, baja):
    posicion = 0
    dia = 0
    while True:
        dia += 1
        posicion += sube
        if posicion >= altura:
            return dia
        posicion -= baja
