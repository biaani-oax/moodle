#!/usr/bin/env python3
"""Verifica los ejercicios "¿Qué imprime?" de una guía de Computación e IA Biaani (.tex). Sin IA.

En cada \\begin{ejercicio}[ID] ... \\end{ejercicio} que tenga un bloque \\begin{codigo} y una \\respuesta:
  1. ejecuta el código con Python (aislado, con límite de tiempo),
  2. compara lo que imprime con el segundo argumento de \\respuesta{...} (varias líneas separadas por " | "),
  3. avisa si un \\senuelo es igual a la respuesta (el error típico no puede ser la respuesta correcta).

Uso:  python materias/computacion-ia/scripts/verificar_guia.py materias/computacion-ia/guias/**/*.tex
Sale con código 1 si algo no coincide.
"""
import re
import subprocess
import sys
from pathlib import Path

TIEMPO = 5


def lee_grupo(s, i, abre, cierra):
    nivel, j = 0, i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == abre:
            nivel += 1
        elif c == cierra:
            nivel -= 1
            if nivel == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError(f"grupo sin cerrar en {i}")


def comandos(cuerpo, nombre):
    """Devuelve el argumento obligatorio de cada \\nombre[opcional]{obligatorio}."""
    out = []
    for m in re.finditer(r"\\" + nombre + r"(?![a-zA-Z])", cuerpo):
        j = m.end()
        if j < len(cuerpo) and cuerpo[j] == "[":
            _, j = lee_grupo(cuerpo, j, "[", "]")
        if j < len(cuerpo) and cuerpo[j] == "{":
            val, _ = lee_grupo(cuerpo, j, "{", "}")
            out.append(val.strip())
    return out


def sin_comentarios(texto):
    # Quita comentarios de LaTeX, pero no dentro de los bloques de código (ahí % es el residuo de Python)
    partes = re.split(r"(\\begin\{codigo\}.*?\\end\{codigo\})", texto, flags=re.S)
    return "".join(p if p.startswith("\\begin{codigo}") else
                   "\n".join(re.sub(r"(?<!\\)%.*", "", l) for l in p.split("\n")) for p in partes)


def verifica(ruta):
    texto = sin_comentarios(Path(ruta).read_text(encoding="utf-8"))
    malos = total = 0
    for m in re.finditer(r"\\begin\{ejercicio\}(\[([^\]]*)\])?(.*?)\\end\{ejercicio\}", texto, flags=re.S):
        ident, cuerpo = m.group(2) or "?", m.group(3)
        codigos = re.findall(r"\\begin\{codigo\}(?:\[[^\]]*\])?\n(.*?)\\end\{codigo\}", cuerpo, flags=re.S)
        respuestas = comandos(cuerpo, "respuesta")
        if not codigos or not respuestas:
            continue
        total += 1
        esperado = [l.strip() for l in respuestas[0].split("|")]
        try:
            r = subprocess.run([sys.executable, "-I", "-c", "\n".join(codigos)], capture_output=True, text=True,
                               timeout=TIEMPO)
            salida = [l.strip() for l in r.stdout.strip().splitlines()]
            error = r.stderr.strip().splitlines()[-1] if r.returncode else ""
        except subprocess.TimeoutExpired:
            salida, error = [], f"tardó más de {TIEMPO} s"
        problemas = []
        if error:
            problemas.append(f"el código falla: {error}")
        elif salida != esperado:
            problemas.append(f"imprime {' | '.join(salida)!r}, la guía dice {' | '.join(esperado)!r}")
        for s in comandos(cuerpo, "senuelo"):
            if [x.strip() for x in s.split("|")] == esperado:
                problemas.append(f"el señuelo {s!r} es igual a la respuesta")
        if problemas:
            malos += 1
            print(f"[FALLA] {ident}: " + "; ".join(problemas))
        else:
            print(f"[OK   ] {ident}: {' | '.join(esperado)}")
    return total, malos


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    total = malos = 0
    for ruta in sys.argv[1:]:
        print(f"== {ruta}")
        t, m = verifica(ruta)
        total, malos = total + t, malos + m
    print(f"\n{total - malos} de {total} ejercicios coinciden.")
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
