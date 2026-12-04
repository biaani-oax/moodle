#!/usr/bin/env python3
"""Extrae la "fuente de verdad" de guías y exámenes Biaani (.tex) a CSV.

Lee los comandos:
  \\respuesta[forma bonita]{forma SymPy}
  \\verifica{expresión SymPy}
  \\senuelo[forma bonita]{forma SymPy}
  \\pista{enunciado}[forma bonita]{forma SymPy}{letra}
y los agrupa por el ID del entorno ejercicio/problema/question que los contiene.

Uso:  python3 extraer_respuestas.py modulos/**/*.tex  > respuestas.csv
Solo usa la biblioteca estándar; la verificación con SymPy va en otro script (Fase 3).
"""
import csv
import re
import sys
from pathlib import Path

COMANDOS = {
    # nombre: firma de argumentos (o = opcional [], m = obligatorio {})
    "respuesta": "om",
    "verifica": "m",
    "senuelo": "om",
    "pista": "momm",
}
ENTORNOS_ID = ("ejercicio", "problema")


def lee_grupo(s, i, abre, cierra):
    """Devuelve (contenido, índice después del cierre) respetando llaves anidadas."""
    assert s[i] == abre
    nivel, j = 0, i
    while j < len(s):
        c = s[j]
        if c == "\\":  # salta \{ \} \[ etc.
            j += 2
            continue
        if c == abre:
            nivel += 1
        elif c == cierra:
            nivel -= 1
            if nivel == 0:
                return s[i + 1 : j], j + 1
        j += 1
    raise ValueError(f"Grupo sin cerrar desde la posición {i}")


def salta_espacios(s, i):
    while i < len(s) and s[i] in " \t\n":
        i += 1
    return i


def lee_args(s, i, firma):
    args = []
    for tipo in firma:
        i = salta_espacios(s, i)
        if tipo == "o":
            if i < len(s) and s[i] == "[":
                val, i = lee_grupo(s, i, "[", "]")
                args.append(val)
            else:
                args.append(None)
        else:
            if i >= len(s) or s[i] != "{":
                raise ValueError(f"Se esperaba '{{' en la posición {i}")
            val, i = lee_grupo(s, i, "{", "}")
            args.append(val)
    return args, i


def quita_comentarios(texto):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", linea) for linea in texto.splitlines())


PATRON = re.compile(
    r"\\begin\{(" + "|".join(ENTORNOS_ID) + r")\}|\\end\{(" + "|".join(ENTORNOS_ID) + r")\}|\\question|\\(" + "|".join(COMANDOS) + r")(?![a-zA-Z])"
)


def extrae(ruta):
    texto = quita_comentarios(Path(ruta).read_text(encoding="utf-8"))
    filas, contexto, n_question = [], "", 0
    i = 0
    while True:
        m = PATRON.search(texto, i)
        if not m:
            break
        linea = texto.count("\n", 0, m.start()) + 1
        if m.group(1):  # \begin{ejercicio}[ID]
            j = salta_espacios(texto, m.end())
            if j < len(texto) and texto[j] == "[":
                contexto, j = lee_grupo(texto, j, "[", "]")
            else:
                contexto = f"{m.group(1)}@L{linea}"
            i = j
            continue
        if m.group(2):  # \end{ejercicio}
            contexto, i = "", m.end()
            continue
        if m.group(0) == "\\question":  # clase exam
            n_question += 1
            contexto, i = f"Q{n_question:02d}", m.end()
            continue
        nombre = m.group(3)
        args, i = lee_args(texto, m.end(), COMANDOS[nombre])
        fila = {"archivo": str(ruta), "linea": linea, "id": contexto or f"L{linea}", "comando": nombre,
                "maquina": "", "bonita": "", "letra": ""}
        if nombre in ("respuesta", "senuelo"):
            fila["bonita"], fila["maquina"] = args[0] or "", args[1]
        elif nombre == "verifica":
            fila["maquina"] = args[0]
        elif nombre == "pista":
            fila["id"] = contexto or f"pista@L{linea}"
            fila["bonita"], fila["maquina"], fila["letra"] = args[1] or "", args[2], args[3]
        filas.append(fila)
    return filas


def main(rutas):
    campos = ["archivo", "linea", "id", "comando", "maquina", "bonita", "letra"]
    w = csv.DictWriter(sys.stdout, fieldnames=campos)
    w.writeheader()
    for r in rutas:
        for fila in extrae(r):
            w.writerow(fila)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
