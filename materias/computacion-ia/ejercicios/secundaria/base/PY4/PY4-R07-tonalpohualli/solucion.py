"""PY4-R07 · La cuenta de los días mexica: solución de referencia (no se entrega al alumno)."""


SIGNOS = ["Cipactli", "Ehécatl", "Calli", "Cuetzpalin", "Cóatl", "Miquiztli", "Mázatl",
          "Tochtli", "Atl", "Itzcuintli", "Ozomatli", "Malinalli", "Ácatl", "Océlotl",
          "Cuauhtli", "Cozcacuauhtli", "Ollin", "Técpatl", "Quiáhuitl", "Xóchitl"]


def fecha_tonal(dia):
    numero = (dia - 1) % 13 + 1
    signo = SIGNOS[(dia - 1) % 20]
    return (numero, signo)
