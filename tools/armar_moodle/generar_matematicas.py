#!/usr/bin/env python3
"""Genera curso.md y los tema.md del curso de Matemáticas (ruta puente) desde lo que ya existe.

Fuentes (todas se leen, ninguna se modifica):
  - materias/matematicas/docs/fase-1-ruta-puente.md   tabla de los 14 módulos + P4 (aprobada el 2026-11-28)
  - materias/matematicas/guias/matematicas-1/base/     si hay <ID>-guia.pdf, la guía queda lista
  - cola de videos de hyperframes (opcional, --cola)   estado del video de cada tema
  - repo biaani-game (opcional, --juego)               si hay data/<ID>/, el tema ya tiene preguntas para el juego

Uso (desde la raíz del repo moodle):
  python3 tools/armar_moodle/generar_matematicas.py --cola ~/git/drafts/hyperframes/cola.md --juego ~/git/biaani-game
  python3 tools/armar_moodle/generar_matematicas.py --forzar     # reescribe también los md que ya existen

Sin --forzar NO toca los md que ya existen (para no perder lo que editaste a mano); solo crea los que faltan.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mdcurso import raiz_repo  # noqa: E402

D = "-definir-"
ORDEN_FAMILIAS = ["F", "S", "P", "D"]
# Datos ya decididos en el canal del videojuego (biaani-game docs/decisiones.md, D-12).
JEFES = {"F3": "El Guardián de las Tiras"}
NOMBRE_JUEGO = {"F3": "Fracciones que sí se juntan"}


def limpiar(t: str) -> str:
    t = re.sub(r"\*+([^*]+)\*+", r"\1", t)
    return t.replace("|", "/").strip()


def leer_ruta(ruta_md: Path) -> list[dict]:
    temas, familia = [], ""
    for linea in ruta_md.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^###\s+([A-Z])\s+·\s+(.+)$", linea)
        if m:
            familia = f"{m.group(1)} · {m.group(2).strip()}"
            continue
        if not re.match(r"^\|\s*[A-Z]\d+\s*\|", linea):
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) < 8:
            continue
        tid, tema, grado, req, estado, razon, ses, concreto = celdas[:8]
        req_ids = re.findall(r"\b[A-Z]\d+\b", req)
        req_otros = [x.strip() for x in req.split(",") if not re.fullmatch(r"\s*[A-Z]\d+\s*", x) and x.strip() not in ("—", "")]
        temas.append({"id": tid, "titulo": limpiar(tema), "grado": limpiar(grado), "req": req_ids,
                      "req_otros": req_otros, "estado": estado.strip("* "), "razon": limpiar(razon),
                      "sesiones": ses, "concreto": limpiar(concreto), "familia": familia})
    return temas


def leer_cola(ruta: Path | None) -> dict[str, dict]:
    if not ruta or not ruta.exists():
        return {}
    filas = {}
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", linea):
            continue
        c = [x.strip() for x in linea.strip().strip("|").split("|")]
        if len(c) >= 7:
            filas[c[1]] = {"estado": c[4], "video": c[5], "nota": c[6]}
    return filas


def yaml_str(t: str) -> str:
    return '"' + t.replace("\\", "\\\\").replace('"', '\\"') + '"'


def pieza_video(tid, cola):
    f = cola.get(tid)
    if f and f["estado"] == "listo" and f["video"]:
        # El video ya existe, pero vive en la carpeta de videos de hfv (fuera del repo): falta decir dónde.
        return ("    estado: pendiente\n"
                f"    archivo: {D}   # el video final es {f['video']}; pon su ruta y cambia estado a listo\n"
                f"    falta: {yaml_str('copiar aquí la ruta del video ' + f['video'])}\n")
    estado = f["estado"] if f else "sin fila en la cola"
    return ("    estado: pendiente\n"
            f"    archivo: {D}\n"
            f"    falta: {yaml_str('video en la cola de hyperframes: ' + estado)}\n")


def pieza_guia(tid, raiz):
    base = raiz / "materias/matematicas/guias/matematicas-1/base"
    pdf, tex = base / f"{tid}-guia.pdf", base / f"{tid}-guia.tex"
    rel = pdf.relative_to(raiz)
    if pdf.exists():
        return f"    estado: listo\n    archivo: {rel}\n"
    if tex.exists():
        falta = "la guía está escrita; falta compilarla (python tools/compilar.py)"
    elif tid == "F3":
        falta = "borrador F3-guia.tex en el canal diversificación de ingresos, con revisión pendiente; falta subirla al repo y compilarla"
    else:
        falta = "guía por escribir"
    return f"    estado: pendiente\n    archivo: {rel}\n    falta: {yaml_str(falta)}\n"


def pieza_juego(tid, juego):
    jefe = JEFES.get(tid, D)
    tiene = juego and (juego / "data" / tid).is_dir()
    falta = ("hay preguntas de muestra y un demo en ramas del repo del juego; falta publicarlo en una dirección"
             if tiene else "nivel del juego por diseñar")
    return (f"    estado: pendiente\n    tipo: url\n    url: {D}\n    jefe: {yaml_str(jefe) if jefe != D else D}\n"
            f"    falta: {yaml_str(falta)}\n")


def tema_md(t: dict, raiz: Path, cola: dict, juego: Path | None, ids: set[str]) -> str:
    tid = t["id"]
    opcional = t["estado"].upper().startswith("OPCIONAL")
    req = [r for r in t["req"] if r in ids]
    titulo_juego = NOMBRE_JUEGO.get(tid)
    aprender = f"Vas a aprender: {t['titulo'][0].lower() + t['titulo'][1:]}."
    if titulo_juego:
        aprender += f" En el juego este tema se llama **{titulo_juego}**."
    material = f"En la academia lo vas a trabajar con: {t['concreto'][0].lower() + t['concreto'][1:]}." if t["concreto"] else ""
    notas = [
        f"- **Grado SEP:** {t['grado']}",
        f"- **Por qué entra:** {t['razon']}",
        f"- **Sesiones:** {t['sesiones']} de 1.5 h",
    ]
    if t["req_otros"]:
        notas.append(f"- **Antes también necesita:** {', '.join(t['req_otros'])}")
    notas.append("- **Fuente:** materias/matematicas/docs/fase-1-ruta-puente.md")
    return f"""---
tipo: tema
id: {tid}
titulo: {yaml_str(t['titulo'])}
familia: {yaml_str(t['familia'])}
etapa: campamento
prerrequisitos: [{', '.join(req)}]
sesiones: {t['sesiones'] or 1}
opcional: {'true' if opcional else 'false'}
visible: true

piezas:
  video:
{pieza_video(tid, cola)}  guia:
{pieza_guia(tid, raiz)}  juego:
{pieza_juego(tid, juego)}  terminal:
    estado: no-aplica
  asistente:
    estado: pendiente
    url: {D}
    falta: "el bot del juego con el tema cargado todavía no tiene dirección"
---

## Qué vas a aprender
{aprender}
{material}

## Cómo trabajar este tema
1. Mira el video.
2. Resuelve la guía con lápiz.
3. Escribe tus resultados en el juego y enfrenta al jefe del tema.
4. Si te atoras, pregúntale al asistente: te da pistas, no la respuesta.

## Notas para el profe
{chr(10).join(notas)}
"""


DX_MD = f"""---
tipo: tema
id: DX
titulo: "Diagnóstico de entrada"
familia: "Diagnóstico"
etapa: campamento
prerrequisitos: []
sesiones: 0.5
opcional: false
visible: true

piezas:
  video:
    estado: no-aplica
  guia:
    estado: pendiente
    archivo: materias/matematicas/examenes/matematicas-1/base/DX-diagnostico.pdf
    nombre: "Diagnóstico para imprimir"
    texto: "Lo resuelves en papel y sin calculadora, en 25 minutos. No es un examen: es tu mapa del tesoro."
    falta: "el diagnóstico todavía no está escrito"
  juego:
    estado: no-aplica
  terminal:
    estado: no-aplica
  asistente:
    estado: no-aplica
---

## Qué vas a aprender
Antes de empezar haces un diagnóstico corto. No se califica: es un **mapa del tesoro** que muestra qué islas ya tienes y en qué tema empiezas.

## Cómo trabajar este tema
1. Resuelve el diagnóstico en papel, sin calculadora (25 minutos).
2. Tu profe lo revisa contigo y te dice en qué tema de cada familia empiezas.
3. Al terminar la ruta lo vuelves a hacer para ver cuánto avanzaste.

## Notas para el profe
- **Estructura:** 4 bloques (F, S, P y D), un reactivo por módulo, de fácil a difícil (unos 15 reactivos).
- **Regla:** en cada familia el alumno empieza en el primer módulo que falla; si acierta todo el bloque, se salta la familia.
- **Fuente:** materias/matematicas/docs/fase-1-ruta-puente.md, sección 2.
"""


def curso_md(ids: list[str]) -> str:
    lista = "\n".join(f"  - {i}" for i in ids)
    return f"""---
tipo: curso
idnumber: mat-puente              # NO cambiar después de subirlo
nombre: "Matemáticas · Ruta puente"
nombre_corto: MAT-PUENTE
categoria: "Cursos / Matemáticas"
categoria_idnumber: [cursos, matematicas]   # "cursos" ya la usa moodle-datos-prueba.php
imagen: {D}
fecha_inicio: {D}
fecha_fin: {D}
visible: false                    # se prende cuando el curso esté listo para alumnos
idioma: ""

inscripcion:
  manual: true
  autoinscripcion: false
  clave_env: CLAVE_MAT_PUENTE

asistente:
  nombre: Asistente de Matemáticas
  url: {D}

carpeta_temas: temas
temas:
{lista}
---

## Resumen
Recupera lo que más se atora en secundaria y bachillerato: fracciones, números con signo, proporciones y ecuaciones. Cada tema trae video, guía para imprimir, juego y un asistente que te da pistas.

## Bienvenida
¡Bienvenida, bienvenido! En este curso avanzas a tu ritmo: cada sábado trabajas un tema en la academia y en casa repasas con el juego. Empiezas con un diagnóstico corto que te dice en qué tema arrancas.

## Cómo entrar y moverte
1. Entra a la página de la academia con el usuario y la contraseña que te da tu profe.
2. En **Mis cursos** abre **Matemáticas · Ruta puente**.
3. Cada tema es una sección. Ve en orden: video, guía, juego y asistente.
4. Cuando termines una actividad, márcala como hecha para ver tu avance.

## Tu asistente
En cada tema hay un asistente al que le puedes preguntar cuando te atores. Te da pistas y te hace preguntas, pero nunca te da la respuesta: la idea es que tú llegues.

## Avisos
Los avisos de tu profe aparecen en **Avisos**, en esta misma sección.

## Mapa de temas
Estos son los temas del curso. No tienes que hacerlos todos: el diagnóstico te dice en cuál empiezas.
"""


def main(argv=None):
    raiz = raiz_repo(Path.cwd())
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", type=Path, default=raiz, help="raíz del repo moodle")
    ap.add_argument("--salida", type=Path, help="carpeta del curso (por omisión materias/matematicas/moodle/puente)")
    ap.add_argument("--cola", type=Path, help="cola.md de hyperframes (repo drafts)")
    ap.add_argument("--juego", type=Path, help="carpeta del repo biaani-game")
    ap.add_argument("--forzar", action="store_true", help="reescribe también los md que ya existen")
    a = ap.parse_args(argv)
    raiz = a.repo.resolve()
    ruta = raiz / "materias/matematicas/docs/fase-1-ruta-puente.md"
    if not ruta.exists():
        print(f"No encuentro {ruta}. Corre el script desde el repo moodle o usa --repo.")
        return 2
    temas = leer_ruta(ruta)
    temas.sort(key=lambda t: (ORDEN_FAMILIAS.index(t["id"][0]) if t["id"][0] in ORDEN_FAMILIAS else 9, t["id"]))
    salida = (a.salida or raiz / "materias/matematicas/moodle/puente").resolve()
    (salida / "temas").mkdir(parents=True, exist_ok=True)
    cola = leer_cola(a.cola)
    if a.cola and not cola:
        print(f"Aviso: no pude leer filas de {a.cola}; los videos quedan como pendientes.")
    ids = {t["id"] for t in temas}
    escritos, saltados = [], []

    def escribir(p: Path, texto: str):
        if p.exists() and not a.forzar:
            saltados.append(p.name)
            return
        p.write_text(texto, encoding="utf-8")
        escritos.append(p.name)

    escribir(salida / "temas" / "DX.md", DX_MD)
    for t in temas:
        escribir(salida / "temas" / f"{t['id']}.md", tema_md(t, raiz, cola, a.juego, ids))
    escribir(salida / "curso.md", curso_md(["DX"] + [t["id"] for t in temas]))
    print(f"Temas en la ruta puente: {len(temas)} (+ diagnóstico)")
    print(f"Escritos: {', '.join(escritos) or 'ninguno'}")
    if saltados:
        print(f"Ya existían y no los toqué (usa --forzar para reescribir): {', '.join(saltados)}")
    print(f"Carpeta: {salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
