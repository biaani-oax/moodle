"""Verifica el temario de Matemáticas (temario/temario.yaml) y genera su tabla legible.

Uso, desde la raíz del repositorio:
    python -I materias/matematicas/scripts/temario.py          # verificar
    python -I materias/matematicas/scripts/temario.py --md     # imprimir docs/temario.md
    python -I materias/matematicas/scripts/temario.py --json   # imprimir el temario como JSON plano

Qué revisa:
  1. Cada ID aparece una sola vez (temas, transversal, fusionados y fuera de matemáticas).
  2. Cada prerrequisito existe y no hay ciclos.
  3. Ningún tema depende de otro de una etapa más alta.
  4. Ningún tema obligatorio depende de uno opcional (si no, quitar el opcional rompería la ruta).
  5. Todos los IDs de los mapas viejos (docs/fase-1-*.md) tienen lugar en el temario.
Requiere PyYAML.
"""
import json
import re
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
TEMARIO = RAIZ / "temario" / "temario.yaml"
MAPAS = [RAIZ / "docs" / "fase-1-mapa-completo.md", RAIZ / "docs" / "fase-1-ruta-puente.md"]
ORDEN = {"entrenamiento": -1, "campamento": 0, "explorador": 1, "conquistador": 2}
ETAPAS_CURSO = ["campamento", "explorador", "conquistador"]
# D5–D7 en los mapas son decisiones de investigacion-metodologias.md, no temas.
NO_SON_TEMAS = {"D5", "D6", "D7"}
PATRON_ID = re.compile(r"(?<![A-Za-z0-9])(GA|AN|AA|AG|AC|AR|AP|N|P|F|S|D|A|V|G|T|E|C|R)(\d+)(?![A-Za-z0-9])")


def cargar():
    with open(TEMARIO, encoding="utf-8") as f:
        return yaml.safe_load(f)


def aplanar(datos):
    temas = {}
    for t in datos.get("entrenamiento", []):
        t = dict(t, curso="entrenamiento", curso_nombre="Entrenamiento")
        t.setdefault("req", [])
        t.setdefault("opcional", False)
        temas.setdefault(t["id"], []).append(t)
    for curso in datos["cursos"]:
        for t in curso["temas"]:
            t = dict(t, curso=curso["id"], curso_nombre=curso["nombre"])
            if t["etapa"] == "entrenamiento":
                t["etapa"] = "?entrenamiento dentro de un curso"
            t.setdefault("req", [])
            t.setdefault("opcional", False)
            temas.setdefault(t["id"], []).append(t)
    return temas


def verificar(datos):
    errores = []
    temas_lista = aplanar(datos)
    for i, lst in temas_lista.items():
        if len(lst) > 1:
            errores.append(f"{i} aparece en {len(lst)} lugares: " + ", ".join(t["curso"] for t in lst))
    temas = {i: lst[0] for i, lst in temas_lista.items()}

    otros = {}
    for t in datos.get("transversal", []):
        otros.setdefault(t["id"], []).append("transversal")
    for viejo, nuevo in datos.get("fusionados", {}).items():
        otros.setdefault(viejo, []).append("fusionados")
        if nuevo not in temas and nuevo not in {t["id"] for t in datos.get("transversal", [])}:
            errores.append(f"{viejo} se fusiona en {nuevo}, que no existe")
    for t in datos.get("fuera_de_matematicas", []):
        otros.setdefault(t["id"], []).append("fuera_de_matematicas")
    for i, donde in otros.items():
        if len(donde) > 1 or i in temas:
            errores.append(f"{i} está repetido: " + ", ".join(donde + (["temas"] if i in temas else [])))

    for t in temas.values():
        if t["etapa"] not in ORDEN:
            errores.append(f"{t['id']}: etapa desconocida '{t['etapa']}'")
            continue
        for r in t["req"]:
            if r not in temas:
                errores.append(f"{t['id']}: prerrequisito {r} no es un tema del temario")
                continue
            q = temas[r]
            if ORDEN[q["etapa"]] > ORDEN[t["etapa"]]:
                errores.append(f"{t['id']} ({t['etapa']}) depende de {r} ({q['etapa']}), que es de una etapa más alta")
            if q["opcional"] and not t["opcional"]:
                errores.append(f"{t['id']} es obligatorio pero depende de {r}, que es opcional")

    # ciclos
    estado = {}

    def visitar(i, pila):
        estado[i] = 1
        for r in temas[i]["req"]:
            if r not in temas:
                continue
            if estado.get(r) == 1:
                errores.append("ciclo: " + " → ".join(pila + [i, r]))
            elif r not in estado:
                visitar(r, pila + [i])
        estado[i] = 2

    for i in temas:
        if i not in estado:
            visitar(i, [])

    # cobertura de los mapas viejos
    conocidos = set(temas) | set(otros) | NO_SON_TEMAS
    for mapa in MAPAS:
        if not mapa.exists():
            continue
        vistos = {a + b for a, b in PATRON_ID.findall(mapa.read_text(encoding="utf-8"))}
        for i in sorted(vistos - conocidos):
            errores.append(f"{i} está en {mapa.name} y no tiene lugar en el temario")
    return temas, errores


def resumen(datos, temas):
    filas = []
    for curso in datos["cursos"]:
        ts = [temas[t["id"]] for t in curso["temas"]]
        por_etapa = {e: [t for t in ts if t["etapa"] == e] for e in ETAPAS_CURSO}
        filas.append((curso["nombre"], por_etapa))
    return filas


def markdown(datos, temas):
    et = datos["etapas"]
    o = []
    o.append("# Temario de Matemáticas: 4 cursos")
    o.append("")
    o.append(f"**Versión {datos['version']} · {datos['fecha']} · {datos['estado']}.** "
             "Este archivo se genera desde `temario/temario.yaml` con `scripts/temario.py --md`; "
             "si algo cambia, se edita el YAML y se vuelve a generar.")
    o.append("")
    o.append("Los IDs son los del mapa (`fase-1-mapa-completo.md` y `fase-1-ruta-puente.md`); no se renombran. "
             "1 sesión = 1.5 h. **Opcional** = puede salir sin romper la ruta: el alumno lo toma según su nivel, su grado o su interés.")
    o.append("")
    o.append("## Niveles y etapas")
    o.append("")
    o.append("| Etapa | Nivel | Qué cubre |")
    o.append("|---|---|---|")
    for k in ORDEN:
        o.append(f"| {et[k]['nombre']} | {et[k]['nivel']} | {et[k]['descripcion']} |")
    o.append("")
    o.append("Entrenamiento es un solo bloque, común a los 4 cursos. Campamento base, Explorador y Conquistador existen dentro de cada curso.")
    o.append("")
    o.append("## Resumen")
    o.append("")
    o.append("| Curso | " + " | ".join(et[k]["nombre"] for k in ETAPAS_CURSO) + " | Opcionales | Sesiones (sin opcionales) |")
    o.append("|---|" + "---|" * (len(ETAPAS_CURSO) + 2))
    ent = [temas[t["id"]] for t in datos.get("entrenamiento", [])]
    tot_t, tot_s, tot_o = len(ent), sum(t["ses"] for t in ent if not t["opcional"]), sum(t["opcional"] for t in ent)
    o.append(f"| Entrenamiento (nivel 0, común) | {len(ent)} temas | | | {tot_o} | {tot_s:g} |")
    for nombre, por_etapa in resumen(datos, temas):
        todos = [t for e in ETAPAS_CURSO for t in por_etapa[e]]
        n_op = sum(t["opcional"] for t in todos)
        ses = sum(t["ses"] for t in todos if not t["opcional"])
        tot_t += len(todos); tot_s += ses; tot_o += n_op
        o.append(f"| {nombre} | " + " | ".join(str(len(por_etapa[e])) for e in ETAPAS_CURSO) + f" | {n_op} | {ses:g} |")
    o.append(f"| **Total** | | | | {tot_o} de {tot_t} temas | {tot_s:g} |")
    o.append("")
    o.append("Nadie recorre todo: el diagnóstico decide dónde empieza cada alumno y cada quien sigue solo su ruta.")
    o.append("")
    def tabla(ts):
        o.append("| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |")
        o.append("|---|---|---|---|---|---|")
        for t in ts:
            req = []
            for r in t["req"]:
                q = temas.get(r)
                req.append(f"{r} ({q['curso_nombre'].split()[0]})" if q and q["curso"] != t["curso"] else r)
            o.append(f"| {t['id']} | {t['tema']} | {', '.join(req) or '—'} | {t['ses']:g} | "
                     f"{'sí' if t['opcional'] else ''} | {t.get('nota', '')} |")
        o.append("")

    if ent:
        o.append("## 0. Entrenamiento (nivel 0, primaria)")
        o.append("")
        o.append(et["entrenamiento"]["descripcion"] + " Grado SEP ⚠️ por verificar (primaria, Fases 3 a 5).")
        o.append("")
        tabla(ent)
    for n, curso in enumerate(datos["cursos"], 1):
        o.append(f"## {n}. {curso['nombre']}")
        o.append("")
        for k in ETAPAS_CURSO:
            ts = [temas[t["id"]] for t in curso["temas"] if t["etapa"] == k]
            if not ts:
                continue
            o.append(f"### {et[k]['nombre']}")
            o.append("")
            tabla(ts)
    o.append("## Transversal (va dentro de los cuatro cursos)")
    o.append("")
    o.append("| ID | Qué es | Cómo entra |")
    o.append("|---|---|---|")
    for t in datos["transversal"]:
        o.append(f"| {t['id']} | {t['tema']} | {t.get('nota', '')} |")
    o.append("")
    o.append("## IDs fusionados (ya no son tema propio)")
    o.append("")
    o.append("| ID viejo | Se da dentro de |")
    o.append("|---|---|")
    for a, b in datos["fusionados"].items():
        o.append(f"| {a} | {b} |")
    o.append("")
    o.append("## Fuera de Matemáticas")
    o.append("")
    o.append("Temas del mapa o de la revisión del 2026-12-12 que van en otra materia.")
    o.append("")
    o.append("| ID | Tema | Va a | Nota |")
    o.append("|---|---|---|---|")
    for t in datos["fuera_de_matematicas"]:
        o.append(f"| {t['id']} | {t['tema']} | `materias/{t['destino']}` | {t.get('nota', '')} |")
    o.append("")
    pend = RAIZ / "temario" / "pendientes.md"
    if pend.exists():
        o.append(pend.read_text(encoding="utf-8").rstrip())
        o.append("")
    return "\n".join(o)


def main(args):
    datos = cargar()
    temas, errores = verificar(datos)
    if "--md" in args:
        print(markdown(datos, temas))
    elif "--json" in args:
        print(json.dumps(list(temas.values()), ensure_ascii=False, indent=1))
    else:
        for nombre, por_etapa in resumen(datos, temas):
            print(f"{nombre}: " + ", ".join(f"{k} {len(v)}" for k, v in por_etapa.items()))
        print(f"Entrenamiento: {len(datos.get('entrenamiento', []))}")
        print(f"{len(temas)} temas, {len(datos['transversal'])} transversales, "
              f"{len(datos['fusionados'])} fusionados, {len(datos['fuera_de_matematicas'])} fuera de matemáticas")
    for e in errores:
        print("ERROR:", e, file=sys.stderr)
    if not errores and "--md" not in args and "--json" not in args:
        print("OK: el temario es consistente y cubre todos los IDs de los mapas.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
