#!/usr/bin/env python3
"""Verificador de física Biaani: la IA propone, el software verifica (sin IA).

Lee los .tex con el extractor de la materia de matemáticas (mismas macros) y revisa:
  1. Cada \\respuesta y cada \\pista va seguida de UN \\verifica antes de la siguiente respuesta.
  2. \\verifica se evalúa con pint (unidades) y se compara con la forma de máquina de \\respuesta:
     - misma dimensión (m/s no es lo mismo que s/m; un número sin unidades no es una rapidez);
     - mismo valor, con tolerancia relativa de 1 % (las respuestas se redondean a 3 cifras).
  3. Si la forma bonita usa \\qty{número}{unidad}, debe decir lo mismo que la forma de máquina.
  4. Cada \\senuelo del mismo ejercicio debe ser DISTINTO de la respuesta (si no, el banco engaña).
  5. Respuestas algebraicas: forma de máquina con prefijo "sym:" (ej. sym: d/t); se comparan con SymPy.

Formas de máquina (pint):  "1.5 m/s", "36 km/h", "100 m / (9.58 s)", "(2*20 m/(9.8 m/s**2))**0.5".
Ojo con pint: "t" es tonelada; use "s" para segundos, "min", "h", "km", "m", "g" (gramo), "N", "J", "W".

Uso (desde la raíz del repo):
  python3 materias/fisica/scripts/verificar.py materias/fisica/**/*.tex
  python3 materias/fisica/scripts/verificar.py archivo.tex --csv tabla.csv   # además guarda el detalle
Sale con código 1 si algo falla. Requiere:  pip install pint sympy
"""
import argparse
import csv
import importlib.util
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
EXTRACTOR = RAIZ / "materias" / "matematicas" / "scripts" / "extraer_respuestas.py"
TOL_REL = 0.01

try:
    import pint
    import sympy
except ImportError:
    sys.exit("Faltan bibliotecas: pip install pint sympy")

ureg = pint.UnitRegistry()
ureg.define("bloque = 1 * meter")  # Minecraft: 1 bloque = 1 m


def carga_extractor():
    spec = importlib.util.spec_from_file_location("extraer_respuestas", EXTRACTOR)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def limpia(expr):
    """Quita espacios finos de LaTeX que a veces se cuelan en la forma de máquina."""
    return expr.replace("\\,", " ").replace("~", " ").strip()


def a_cantidad(expr):
    q = ureg.parse_expression(limpia(expr))
    if not isinstance(q, pint.Quantity):
        q = ureg.Quantity(q, "dimensionless")
    return q


def compara(resp, ver):
    """Devuelve (ok, detalle) comparando dos formas de máquina."""
    if resp.startswith("sym:") or ver.startswith("sym:"):
        a, b = (sympy.sympify(x.removeprefix("sym:").strip()) for x in (resp, ver))
        ok = sympy.simplify(a - b) == 0
        return ok, f"{a}  vs  {b}"
    r, v = a_cantidad(resp), a_cantidad(ver)
    if r.dimensionality != v.dimensionality:
        return False, f"dimensión distinta: {r.dimensionality} vs {v.dimensionality}"
    v_en_r = v.to(r.units).magnitude
    rm = r.magnitude
    err = abs(v_en_r - rm) / max(abs(v_en_r), 1e-300)
    return err <= TOL_REL, f"{rm:g} {r.units:~}  vs  {v_en_r:.6g} {r.units:~}  (error {err:.2%})"


QTY = re.compile(r"\\qty\s*\{([^{}]*)\}\s*\{([^{}]*)\}")
SIUNIT = {r"\percent": "percent", r"\per": "/", r"\metre": "m", r"\second": "s", r"\kilo": "k", r"\squared": "**2"}


def bonita_vs_maquina(bonita, maquina):
    """Si la forma bonita es \\qty{n}{u}, comprueba que coincide con la de máquina (sin tolerancia extra)."""
    m = QTY.search(bonita or "")
    if not m or maquina.startswith("sym:"):
        return True, ""
    num = m.group(1).replace(" ", "")
    num = re.sub(r"\+-.*", "", num)  # incertidumbre: se compara el valor central
    unidad = m.group(2)
    for k, v in SIUNIT.items():
        unidad = unidad.replace(k, v)
    unidad = re.sub(r"(?<=[A-Za-z])\.(?=[A-Za-z])", "*", unidad)  # siunitx: m.s = m·s
    try:
        ok, det = compara(f"({num}) ({unidad})", maquina)
    except Exception as e:  # noqa: BLE001
        return False, f"no pude leer \\qty{{{m.group(1)}}}{{{m.group(2)}}}: {e}"
    return ok, "" if ok else f"la forma bonita dice otra cosa: {det}"


def agrupa(filas):
    """Arma grupos respuesta→verifica→señuelos en el orden del archivo."""
    grupos, actual = [], None
    for f in filas:
        c = f["comando"]
        if c in ("respuesta", "pista"):
            actual = {"fila": f, "verifica": [], "senuelos": []}
            grupos.append(actual)
        elif c == "verifica":
            if actual is None:
                grupos.append({"fila": f, "huerfano": True, "verifica": [], "senuelos": []})
            else:
                actual["verifica"].append(f)
        elif c == "senuelo" and actual is not None:
            actual["senuelos"].append(f)
    return grupos


def revisa(rutas):
    ext = carga_extractor()
    resultados = []
    for ruta in rutas:
        for g in agrupa(ext.extrae(ruta)):
            f = g["fila"]
            base = {"archivo": f["archivo"], "linea": f["linea"], "id": f["id"], "respuesta": f["maquina"]}
            if g.get("huerfano"):
                resultados.append({**base, "estado": "FALLA", "detalle": "\\verifica sin \\respuesta antes"})
                continue
            if len(g["verifica"]) != 1:
                resultados.append({**base, "estado": "FALLA",
                                   "detalle": f"se esperaba 1 \\verifica y hay {len(g['verifica'])}"})
                continue
            ver = g["verifica"][0]["maquina"]
            problemas = []
            try:
                ok, det = compara(f["maquina"], ver)
                if not ok:
                    problemas.append(det)
            except Exception as e:  # noqa: BLE001
                ok, det = False, ""
                problemas.append(f"no se pudo evaluar: {e}")
            okb, detb = bonita_vs_maquina(f["bonita"], f["maquina"])
            if not okb:
                problemas.append(detb)
            for s in g["senuelos"]:
                try:
                    igual, _ = compara(s["maquina"], f["maquina"])
                except Exception:  # noqa: BLE001  (dimensiones raras = distinto, que es lo que queremos)
                    igual = False
                if igual:
                    problemas.append(f"el señuelo {s['maquina']!r} es igual a la respuesta")
            resultados.append({**base, "estado": "OK" if not problemas else "FALLA",
                               "detalle": det if not problemas else "; ".join(problemas)})
    return resultados


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tex", nargs="+")
    ap.add_argument("--csv", help="guarda el detalle en este CSV")
    ap.add_argument("-q", "--quiet", action="store_true", help="solo muestra las fallas")
    a = ap.parse_args()
    res = revisa(a.tex)
    for r in res:
        if r["estado"] == "FALLA" or not a.quiet:
            print(f"{r['estado']:5}  {Path(r['archivo']).name}:{r['linea']}  {r['id']:12}  {r['detalle']}")
    fallas = sum(r["estado"] == "FALLA" for r in res)
    print(f"\n{len(res) - fallas} de {len(res)} respuestas verificadas; {fallas} fallas.")
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(res[0]) if res else ["estado"])
            w.writeheader()
            w.writerows(res)
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
