#!/usr/bin/env python3
"""Compila un .tex de Biaani con la clase y la marca compartidas (materias/_comun/latex).

Uso:
  python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex
  python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex --sol   # solucionario
  python tools/compilar.py archivo.tex --dry-run                                      # solo muestra el comando

Qué hace: pone la carpeta compartida en TEXINPUTS (para que se encuentren biaani-guia.cls,
biaani-marca.sty y biaani.lua desde cualquier carpeta) y corre latexmk con LuaLaTeX.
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
