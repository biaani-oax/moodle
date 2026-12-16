#!/usr/bin/env python3
"""Compila un .tex de Biaani con la clase y la marca compartidas (materias/_comun/latex).

Uso:
  python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex
  python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex --sol   # solucionario
  python tools/compilar.py archivo.tex --dry-run                                      # solo muestra el comando

Qué hace: pone la carpeta compartida en TEXINPUTS (para que se encuentren biaani-guia.cls,
biaani-marca.sty y biaani.lua desde cualquier carpeta) y corre latexmk con LuaLaTeX.
Si la materia tiene `latex/` (macros propias, p. ej. biaani-fisica.sty) o `figuras/`, también entran a TEXINPUTS.
Las figuras de apoyo se guardan en SVG: antes de compilar, cada figuras/*.svg sin PDF (o más nuevo que su PDF)
se convierte con rsvg-convert o Inkscape (el que esté instalado).
Con --sol el PDF se llama <archivo>-sol.pdf (el nombre termina en "-sol" y eso activa el solucionario).
Imágenes: las figuras se guardan en SVG (carpeta figuras/ junto al .tex). Antes de compilar, cada SVG nuevo o
modificado se convierte a PDF con Inkscape o rsvg-convert (el que haya); el PDF no se sube al repo.
Requiere TeX Live o MiKTeX con LuaLaTeX y latexmk.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
COMUN = RAIZ / "materias" / "_comun" / "latex"
# Íconos PDF del kit de marca (submódulo marca/ → biaani-oax/biaani). Opcional.
ICONOS = RAIZ / "marca" / "kit-marca" / "latex" / "iconos"


def materia_de(tex):
    """Devuelve materias/<materia> si el archivo vive dentro de una materia."""
    try:
        rel = tex.relative_to(RAIZ / "materias")
    except ValueError:
        return None
    return RAIZ / "materias" / rel.parts[0] if len(rel.parts) > 1 else None


def svg_a_pdf(carpeta, dry_run=False):
    """Convierte cada .svg de la carpeta a .pdf si falta o está viejo. Devuelve cuántos convirtió."""
    rsvg, inkscape = shutil.which("rsvg-convert"), shutil.which("inkscape")
    n = 0
    for svg in sorted(carpeta.glob("*.svg")):
        pdf = svg.with_suffix(".pdf")
        if pdf.exists() and pdf.stat().st_mtime >= svg.stat().st_mtime:
            continue
        if rsvg:
            cmd = [rsvg, "-f", "pdf", "-o", str(pdf), str(svg)]
        elif inkscape:
            cmd = [inkscape, str(svg), "--export-type=pdf", f"--export-filename={pdf}"]
        else:
            print(f"Aviso: no hay rsvg-convert ni inkscape; {svg.name} queda sin PDF.")
            continue
        print("SVG -> PDF:", svg.name)
        if not dry_run:
            subprocess.run(cmd, check=True)
        n += 1
    return n
def convierte_svg(carpeta, dry_run=False):
    """Convierte figuras/*.svg a PDF si el PDF no existe o es más viejo que el SVG."""
    svgs = sorted((carpeta / "figuras").glob("*.svg")) if (carpeta / "figuras").is_dir() else []
    pendientes = [s for s in svgs if not s.with_suffix(".pdf").exists()
                  or s.with_suffix(".pdf").stat().st_mtime < s.stat().st_mtime]
    if not pendientes:
        return
    if shutil.which("inkscape"):
        cmd = lambda s: ["inkscape", str(s), "--export-type=pdf", f"--export-filename={s.with_suffix('.pdf')}"]
    elif shutil.which("rsvg-convert"):
        cmd = lambda s: ["rsvg-convert", "-f", "pdf", "-o", str(s.with_suffix(".pdf")), str(s)]
    else:
        print("Aviso: no encontré inkscape ni rsvg-convert; las figuras SVG no se verán en el PDF.")
        return
    for s in pendientes:
        print("SVG -> PDF:", s.name)
        if not dry_run:
            subprocess.run(cmd(s), check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tex", help="archivo .tex a compilar")
    ap.add_argument("--sol", action="store_true", help="genera el solucionario (<archivo>-sol.pdf)")
    ap.add_argument("--dry-run", action="store_true", help="muestra el comando sin ejecutarlo")
    a = ap.parse_args()

    tex = Path(a.tex).resolve()
    if not tex.is_file():
        sys.exit(f"No existe: {tex}")
    if not COMUN.is_dir():
        sys.exit(f"No encuentro la carpeta compartida: {COMUN}")

    cmd = ["latexmk", "-lualatex", "-interaction=nonstopmode", "-halt-on-error"]
    if a.sol:
        cmd.append(f"-jobname={tex.stem}-sol")
    cmd.append(tex.name)

    env = dict(os.environ)
    # La barra doble final hace que TeX busque también en subcarpetas; el separador final conserva las rutas del sistema.
    rutas = [f"{COMUN}//"]
    materia = materia_de(tex)
    if materia:
        for sub in ("latex", "figuras"):
            if (materia / sub).is_dir():
                rutas.append(f"{materia / sub}//")
        if (materia / "figuras").is_dir():
            svg_a_pdf(materia / "figuras", a.dry_run)
    # La clase v0.2 de materias/_comun va primero; el kit de marca solo aporta los íconos.
    rutas = [f"{COMUN}//"] + ([f"{ICONOS}//"] if ICONOS.is_dir() else [])
    env["TEXINPUTS"] = os.pathsep.join(rutas + [env.get("TEXINPUTS", "")])

    print("Carpeta:", tex.parent)
    print("TEXINPUTS:", env["TEXINPUTS"])
    print("Comando:", " ".join(cmd))
    convierte_svg(tex.parent, a.dry_run)
    if a.dry_run:
        return
    sys.exit(subprocess.run(cmd, cwd=tex.parent, env=env).returncode)


if __name__ == "__main__":
    main()
