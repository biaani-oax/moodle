#!/usr/bin/env python3
"""Verificador de retos de Programación Biaani. La IA propone, el software verifica.

Busca retos dentro de las carpetas que le des y los califica sin IA:
  * Reto con pruebas (carpeta con test_*.py): corre pytest contra solucion.py (--ref) o alumno.py (--alumno).
  * Problema de entrada/salida (carpeta con casos/*.in y *.out, estilo OMI/omegaUp): ejecuta
    solucion.py y/o solucion.cpp con cada .in y compara su salida con el .out.

Uso (desde la raíz del repo):
  python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --ref
  python materias/programacion/scripts/verificar.py <carpeta-del-reto> --alumno
  python materias/programacion/scripts/verificar.py <carpeta> --plantilla   # alumno.py SIN resolver debe FALLAR
  python materias/programacion/scripts/verificar.py <carpeta> --ref --solo PY4-R03

--ref        califica las soluciones de referencia (lo que corre Edgardo antes de publicar). Es el modo por defecto.
--alumno     califica alumno.py (lo que corre el alumno en su computadora).
--plantilla  revisa que las pruebas sí detecten un alumno.py vacío (si una plantilla pasa, la prueba es floja).
Sale con código 0 si todo salió como se esperaba; 1 si hubo fallas.
Requiere Python 3.9+ y pytest; para C++, g++ con -std=gnu++20 (el mismo estándar que la IOI 2025).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TIEMPO = 5  # segundos por caso de entrada/salida


def busca_retos(raices):
    retos = []
    for raiz in raices:
        raiz = Path(raiz)
        candidatos = [raiz] + sorted(p for p in raiz.rglob("*") if p.is_dir())
        for d in candidatos:
            if "__pycache__" in d.parts or d.name.startswith("."):
                continue
            if any(d.glob("test_*.py")):
                retos.append(("pytest", d))
            elif (d / "casos").is_dir():
                retos.append(("io", d))
    return retos


def corre_pytest(d, modo):
    env = dict(os.environ)
    env["BIAANI_MODO"] = "ref" if modo == "ref" else "alumno"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--import-mode=importlib",
                        "--rootdir", str(d.parent), str(d)], capture_output=True, text=True, env=env)
    lineas = r.stdout.strip().splitlines()
    resumen = next((l.strip("= ") for l in reversed(lineas) if re.search(r"\d+ (passed|failed|error)", l)),
                   lineas[-1] if lineas else "(sin salida)")
    resumen = resumen.replace("passed", "pasan").replace("failed", "fallan").replace("errors", "errores")
    return r.returncode == 0, resumen, r.stdout


def normaliza(texto):
    return [linea.split() for linea in texto.strip().splitlines()]


def compila_cpp(fuente, carpeta_tmp):
    exe = Path(carpeta_tmp) / "sol"
    r = subprocess.run(["g++", "-std=gnu++20", "-O2", "-pipe", "-o", str(exe), str(fuente)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None, r.stderr
    return [str(exe)], ""


def corre_io(d, modo):
    nombre = "solucion" if modo == "ref" else "alumno"
    programas = []
    tmp = tempfile.mkdtemp(prefix="biaani-")
    try:
        if (d / f"{nombre}.py").exists():
            programas.append(("py", [sys.executable, "-I", str(d / f"{nombre}.py")]))
        if (d / f"{nombre}.cpp").exists():
            if shutil.which("g++") is None:
                programas.append(("cpp", None))
            else:
                cmd, err = compila_cpp(d / f"{nombre}.cpp", tmp)
                if cmd is None:
                    return False, "C++ no compila:\n" + err[-800:], ""
                programas.append(("cpp", cmd))
        if not programas:
            return False, f"no hay {nombre}.py ni {nombre}.cpp", ""
        casos = sorted((d / "casos").glob("*.in"))
        if not casos:
            return False, "la carpeta casos/ no tiene .in", ""
        fallas, detalle = [], []
        for lenguaje, cmd in programas:
            if cmd is None:
                detalle.append("cpp: g++ no instalado, se omitió")
                continue
            for caso in casos:
                esperado = caso.with_suffix(".out")
                if not esperado.exists():
                    fallas.append(f"{lenguaje}:{caso.name} sin .out")
                    continue
                try:
                    r = subprocess.run(cmd, stdin=caso.open("rb"), capture_output=True, timeout=TIEMPO)
                except subprocess.TimeoutExpired:
                    fallas.append(f"{lenguaje}:{caso.stem} tardó más de {TIEMPO} s")
                    continue
                salida = r.stdout.decode("utf-8", "replace")
                if r.returncode != 0:
                    fallas.append(f"{lenguaje}:{caso.stem} terminó con error {r.returncode}")
                elif normaliza(salida) != normaliza(esperado.read_text(encoding="utf-8")):
                    fallas.append(f"{lenguaje}:{caso.stem} salida distinta")
            detalle.append(f"{lenguaje}: {len(casos)} casos")
        resumen = "; ".join(detalle) + (" · FALLAS: " + ", ".join(fallas) if fallas else "")
        return not fallas, resumen, ""
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("carpetas", nargs="+", help="carpetas con retos (se buscan dentro, recursivamente)")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--ref", action="store_true", help="califica solucion.py / solucion.cpp (por defecto)")
    g.add_argument("--alumno", action="store_true", help="califica alumno.py / alumno.cpp")
    g.add_argument("--plantilla", action="store_true", help="alumno.py sin resolver debe fallar")
    ap.add_argument("--solo", help="solo retos cuyo nombre de carpeta empiece así (ej. PY4-R03)")
    ap.add_argument("-v", "--detalle", action="store_true", help="muestra la salida completa de pytest si falla")
    a = ap.parse_args()
    modo = "alumno" if (a.alumno or a.plantilla) else "ref"

    retos = busca_retos(a.carpetas)
    if a.solo:
        retos = [(t, d) for t, d in retos if d.name.startswith(a.solo)]
    if not retos:
        sys.exit("No encontré retos (carpetas con test_*.py o con casos/).")

    titulo = {"ref": "soluciones de referencia", "alumno": "archivos del alumno"}[modo]
    if a.plantilla:
        titulo = "plantillas sin resolver (deben fallar)"
    print(f"Verificando {len(retos)} retos · {titulo}\n")
    malos = 0
    for tipo, d in retos:
        if tipo == "pytest":
            paso, resumen, salida = corre_pytest(d, modo)
        else:
            if a.plantilla:
                continue  # los problemas de entrada/salida no traen plantilla que deba fallar
            paso, resumen, salida = corre_io(d, modo)
        bien = (not paso) if a.plantilla else paso
        marca = "OK   " if bien else "FALLA"
        if a.plantilla and bien:
            resumen = "las pruebas detectan la plantilla vacía · " + resumen
        if not bien:
            malos += 1
        print(f"[{marca}] {d.name:<28} {resumen}")
        if not bien and a.detalle and salida:
            print(salida)
    print(f"\n{len(retos) - malos} bien, {malos} con fallas.")
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
