#!/usr/bin/env python3
"""Genera curso.md y los tema.md de un curso de Matemáticas desde lo que ya existe en los repos.

Cursos que sabe armar:
  numero   Matemáticas · Número y proporción (temario de 4 cursos, temario/temario.yaml)  ← primer curso
  puente   Matemáticas · Ruta puente (los 14 módulos aprobados el 2026-11-28)

Fuentes (todas se leen, ninguna se modifica):
  - temario.yaml (--temario)                          temas, etapas, prerrequisitos y sesiones del curso
  - materias/matematicas/docs/fase-1-ruta-puente.md   grado SEP, razón y material de clase de F, S, P y D
  - materias/matematicas/docs/fase-1-mapa-completo.md grado SEP y razón de los demás temas
  - materias/matematicas/guias/matematicas-1/{base,avanzado}/   si hay <ID>-guia.pdf, la guía queda lista
  - cola de videos de hyperframes (--cola)            estado del video de cada tema
  - repo biaani-game (--juego)                        si hay data/<ID>/, el tema ya tiene preguntas para el juego

Uso (desde la raíz del repo moodle). El temario de 4 cursos vive por ahora en una rama sin unir:
  git show origin/claude/project-thread-97yjgo:materias/matematicas/temario/temario.yaml > /tmp/temario.yaml
  python3 tools/armar_moodle/generar_matematicas.py --temario /tmp/temario.yaml \\
      --cola ~/git/drafts/hyperframes/cola.md --juego ~/git/biaani-game
  python3 tools/armar_moodle/generar_matematicas.py --curso puente     # el curso de la ruta puente

Sin --forzar NO toca los md que ya existen (para no perder lo que editaste a mano); solo crea los que faltan.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mdcurso import raiz_repo  # noqa: E402

import yaml  # noqa: E402  (mdcurso ya avisa si falta)

D = "-definir-"
# Datos ya decididos en el canal del videojuego (biaani-game docs/decisiones.md, D-12).
JEFES = {"F3": "El Guardián de las Tiras"}
NOMBRE_JUEGO = {"F3": "Fracciones que sí se juntan"}
FAMILIAS = {"F": "Fracciones", "S": "Números con signo", "N": "Número", "P": "Proporcionalidad",
            "D": "Álgebra", "AN": "Teoría de números"}


def limpiar(t: str) -> str:
    t = re.sub(r"\*+([^*]+)\*+", r"\1", t)
    return t.replace("|", "/").strip()


def yaml_str(t: str) -> str:
    return '"' + str(t).replace("\\", "\\\\").replace('"', '\\"') + '"'


def familia_de(tid: str) -> str:
    pref = re.match(r"[A-Z]+", tid).group(0)
    return f"{pref} · {FAMILIAS.get(pref, pref)}"


def leer_tablas(*rutas: Path) -> dict[str, dict]:
    """Filas '| ID | Tema | Grado | Prerreq | Estado | Razón | Ses. | (Concreto o Pista avanzada) |' de los mapas."""
    filas: dict[str, dict] = {}
    for ruta in rutas:
        if not ruta.exists():
            continue
        es_ruta = "ruta-puente" in ruta.name
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            if not re.match(r"^\|\s*[A-Z]+\d+\s*\|", linea):
                continue
            c = [x.strip() for x in linea.strip().strip("|").split("|")]
            if len(c) < 8 or (c[0] in filas and not es_ruta):
                continue
            filas[c[0]] = {"titulo": limpiar(c[1]), "grado": limpiar(c[2]), "req": re.findall(r"\b[A-Z]+\d+\b", c[3]),
                           "estado": c[4].strip("* "), "razon": limpiar(c[5]), "sesiones": c[6],
                           "concreto": limpiar(c[7]) if es_ruta else ""}
    return filas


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


def pieza_video(tid, cola):
    f = cola.get(tid)
    if f and f["estado"] == "listo" and f["video"]:
        # El video ya existe, pero vive en la carpeta de videos de hfv (fuera del repo): falta decir dónde.
        return ("    estado: pendiente\n"
                f"    archivo: {D}   # el video final es {f['video']}; pon su ruta y cambia estado a listo\n"
                f"    falta: {yaml_str('copiar aquí la ruta del video ' + f['video'])}\n")
    estado = f["estado"] if f else "sin fila en la cola"
    return f"    estado: pendiente\n    archivo: {D}\n    falta: {yaml_str('video en la cola de hyperframes: ' + estado)}\n"


def pieza_guia(tid, raiz, pista="base"):
    base = raiz / f"materias/matematicas/guias/matematicas-1/{pista}"
    pdf, tex = base / f"{tid}-guia.pdf", base / f"{tid}-guia.tex"
    rel = pdf.relative_to(raiz)
    if pdf.exists():
        return f"    estado: listo\n    archivo: {rel}\n"
    if tex.exists():
        falta = "la guía está escrita; falta compilarla (python tools/compilar.py)"
    elif tid == "F3":
        falta = ("borrador F3-guia.tex en el canal diversificación de ingresos, con revisión pendiente; "
                 "falta subirla al repo y compilarla")
    else:
        falta = "guía por escribir"
    return f"    estado: pendiente\n    archivo: {rel}\n    falta: {yaml_str(falta)}\n"


def pieza_juego(tid, juego):
    jefe = JEFES.get(tid)
    tiene = juego and (juego / "data" / tid).is_dir()
    falta = ("hay preguntas de muestra y un demo en ramas del repo del juego; falta publicarlo en una dirección"
             if tiene else "nivel del juego por diseñar")
    return (f"    estado: pendiente\n    tipo: url\n    url: {D}\n    jefe: {yaml_str(jefe) if jefe else D}\n"
            f"    falta: {yaml_str(falta)}\n")


def tema_md(t: dict, raiz: Path, cola: dict, juego: Path | None, nombres: dict[str, str], fuera: dict[str, str]) -> str:
    """t: id, titulo, etapa, req, sesiones, opcional, nota_temario, grado, razon, concreto, fuente."""
    tid = t["id"]
    titulo_juego = NOMBRE_JUEGO.get(tid)
    aprender = f"Vas a aprender: {t['titulo'][0].lower() + t['titulo'][1:]}."
    if titulo_juego:
        aprender += f" En el juego este tema se llama **{titulo_juego}**."
    if t.get("concreto"):
        aprender += f"\nEn la academia lo vas a trabajar con: {t['concreto'][0].lower() + t['concreto'][1:]}."
    if t["etapa"] == "conquistador":
        aprender += "\nEs un tema de concurso: problemas para pensar, discutir en equipo y explicar cómo llegaste."
    notas = []
    if t.get("grado"):
        notas.append(f"- **Grado SEP:** {t['grado']}")
    if t.get("razon"):
        notas.append(f"- **Por qué entra:** {t['razon']}")
    if t.get("nota_temario"):
        notas.append(f"- **Nota del temario:** {t['nota_temario']}")
    notas.append(f"- **Sesiones:** {t['sesiones']} de 1.5 h")
    notas.append(f"- **Fuente:** {t['fuente']}")
    otros = {r: fuera[r] for r in t["req"] if r not in nombres and r in fuera}
    nombres_yaml = ""
    if otros:
        nombres_yaml = "nombres_prerrequisitos:   # temas de otro curso o de Entrenamiento\n" + "".join(
            f"  {r}: {yaml_str(n)}\n" for r, n in otros.items())
    pista = "avanzado" if t["etapa"] == "conquistador" else "base"
    pasos = ("1. Mira el video.\n2. Resuelve la guía con lápiz.\n"
             "3. Escribe tus resultados en el juego y enfrenta al jefe del tema.\n"
             "4. Si te atoras, pregúntale al asistente: te da pistas, no la respuesta.")
    return f"""---
tipo: tema
id: {tid}
titulo: {yaml_str(t['titulo'])}
familia: {yaml_str(familia_de(tid))}
etapa: {t['etapa']}
prerrequisitos: [{', '.join(t['req'])}]
{nombres_yaml}sesiones: {t['sesiones'] or 1}
opcional: {'true' if t['opcional'] else 'false'}
visible: true

piezas:
  video:
{pieza_video(tid, cola)}  guia:
{pieza_guia(tid, raiz, pista)}  juego:
{pieza_juego(tid, juego)}  terminal:
    estado: no-aplica
  asistente:
    estado: pendiente
    url: {D}
    falta: "el bot del juego con el tema cargado todavía no tiene dirección"
---

## Qué vas a aprender
{aprender}

## Cómo trabajar este tema
{pasos}

## Notas para el profe
{chr(10).join(notas)}
"""


def dx_md(nota_extra: str = "") -> str:
    extra = f"\n- **Propuesta del temario:** {nota_extra}" if nota_extra else ""
    return f"""---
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
3. Al terminar el curso lo vuelves a hacer para ver cuánto avanzaste.

## Notas para el profe
- **Estructura:** un bloque por familia, un reactivo por tema, de fácil a difícil.
- **Regla:** en cada familia el alumno empieza en el primer tema que falla; si acierta todo el bloque, se salta la familia.{extra}
- **Fuente:** materias/matematicas/docs/fase-1-ruta-puente.md, sección 2, y temario.yaml (transversal).
"""


CURSOS = {
    "numero": {
        "idnumber": "mat-numero", "nombre": "Matemáticas · Número y proporción", "corto": "MAT-NUMERO",
        "clave": "CLAVE_MAT_NUMERO", "carpeta": "numero",
        "resumen": ("Fracciones, números con signo, decimales, potencias, proporciones y porcentajes, desde lo "
                    "básico hasta problemas de concurso. Cada tema trae video, guía para imprimir, juego y un "
                    "asistente que te da pistas."),
        "bienvenida": ("¡Bienvenida, bienvenido! Este curso tiene tres etapas: **Campamento base** para dominar "
                       "lo básico, **Explorador** con lo que ves en la escuela y **Conquistador** para concursos. "
                       "Cada sábado trabajas un tema en la academia y en casa repasas con el juego. Empiezas con "
                       "un diagnóstico corto que te dice en qué tema arrancas."),
    },
    "puente": {
        "idnumber": "mat-puente", "nombre": "Matemáticas · Ruta puente", "corto": "MAT-PUENTE",
        "clave": "CLAVE_MAT_PUENTE", "carpeta": "puente",
        "resumen": ("Recupera lo que más se atora en secundaria y bachillerato: fracciones, números con signo, "
                    "proporciones y ecuaciones. Cada tema trae video, guía para imprimir, juego y un asistente "
                    "que te da pistas."),
        "bienvenida": ("¡Bienvenida, bienvenido! En este curso avanzas a tu ritmo: cada sábado trabajas un tema "
                       "en la academia y en casa repasas con el juego. Empiezas con un diagnóstico corto que te "
                       "dice en qué tema arrancas."),
    },
}


def curso_md(c: dict, ids: list[str]) -> str:
    lista = "\n".join(f"  - {i}" for i in ids)
    return f"""---
tipo: curso
idnumber: {c['idnumber']}              # NO cambiar después de subirlo
nombre: {yaml_str(c['nombre'])}
nombre_corto: {c['corto']}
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
  clave_env: {c['clave']}

asistente:
  nombre: Asistente de Matemáticas
  url: {D}

carpeta_temas: temas
temas:
{lista}
---

## Resumen
{c['resumen']}

## Bienvenida
{c['bienvenida']}

## Cómo entrar y moverte
1. Entra a la página de la academia con el usuario y la contraseña que te da tu profe.
2. En **Mis cursos** abre **{c['nombre']}**.
3. Cada tema es una sección. Ve en orden: video, guía, juego y asistente.
4. Cuando termines una actividad, márcala como hecha para ver tu avance.

## Tu asistente
En cada tema hay un asistente al que le puedes preguntar cuando te atores. Te da pistas y te hace preguntas, pero nunca te da la respuesta: la idea es que tú llegues.

## Avisos
Los avisos de tu profe aparecen en **Avisos**, en esta misma sección.

## Mapa de temas
Estos son los temas del curso. No tienes que hacerlos todos: el diagnóstico te dice en cuál empiezas.
"""


def temas_numero(temario: dict, tablas: dict) -> tuple[list[dict], dict[str, str], str]:
    curso = next(c for c in temario["cursos"] if c["id"] == "numero")
    fuera = {t["id"]: f"{t['tema']} · Entrenamiento" for t in temario.get("entrenamiento", [])}
    for c in temario["cursos"]:
        for t in c["temas"]:
            fuera.setdefault(t["id"], f"{t['tema']} · curso {c['nombre']}")
    temas = []
    for t in curso["temas"]:
        fila = tablas.get(t["id"], {})
        temas.append({
            "id": t["id"], "titulo": str(t["tema"]), "etapa": t["etapa"], "req": [str(r) for r in t.get("req", [])],
            "sesiones": t.get("ses", 1), "opcional": bool(t.get("opcional")), "nota_temario": t.get("nota", ""),
            "grado": fila.get("grado", ""), "razon": fila.get("razon", ""), "concreto": fila.get("concreto", ""),
            "fuente": "temario.yaml (rama claude/project-thread-97yjgo)" + (" y mapas de docs/" if fila else ""),
        })
    dx = next((x for x in temario.get("transversal", []) if x["id"] == "DX"), {})
    return temas, fuera, dx.get("nota", "")


def temas_puente(tablas: dict) -> list[dict]:
    orden = ["F", "S", "P", "D"]
    ids = sorted((k for k in tablas if re.fullmatch(r"[FSPD][1-4]", k)), key=lambda k: (orden.index(k[0]), k))
    return [{"id": k, "titulo": tablas[k]["titulo"], "etapa": "campamento", "req": tablas[k]["req"],
             "sesiones": tablas[k]["sesiones"], "opcional": tablas[k]["estado"].upper().startswith("OPCIONAL"),
             "nota_temario": "", "grado": tablas[k]["grado"], "razon": tablas[k]["razon"],
             "concreto": tablas[k]["concreto"], "fuente": "materias/matematicas/docs/fase-1-ruta-puente.md"}
            for k in ids]


def main(argv=None):
    raiz = raiz_repo(Path.cwd())
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--curso", choices=sorted(CURSOS), default="numero")
    ap.add_argument("--repo", type=Path, default=raiz, help="raíz del repo moodle")
    ap.add_argument("--temario", type=Path, help="temario.yaml (por omisión materias/matematicas/temario/temario.yaml)")
    ap.add_argument("--salida", type=Path, help="carpeta del curso (por omisión materias/matematicas/moodle/<curso>)")
    ap.add_argument("--cola", type=Path, help="cola.md de hyperframes (repo drafts)")
    ap.add_argument("--juego", type=Path, help="carpeta del repo biaani-game")
    ap.add_argument("--forzar", action="store_true", help="reescribe también los md que ya existen")
    a = ap.parse_args(argv)
    raiz = a.repo.resolve()
    docs = raiz / "materias/matematicas/docs"
    tablas = leer_tablas(docs / "fase-1-ruta-puente.md", docs / "fase-1-mapa-completo.md")
    if not tablas:
        print(f"No encuentro los mapas en {docs}. Corre el script desde el repo moodle o usa --repo.")
        return 2
    c = CURSOS[a.curso]
    fuera: dict[str, str] = {}
    nota_dx = ""
    if a.curso == "numero":
        ruta_t = a.temario or raiz / "materias/matematicas/temario/temario.yaml"
        if not ruta_t.exists():
            print(f"No encuentro {ruta_t}. Sácalo de la rama con:\n  git show origin/claude/project-thread-97yjgo:"
                  "materias/matematicas/temario/temario.yaml > /tmp/temario.yaml\ny usa --temario /tmp/temario.yaml")
            return 2
        temas, fuera, nota_dx = temas_numero(yaml.safe_load(ruta_t.read_text(encoding="utf-8")), tablas)
    else:
        temas = temas_puente(tablas)
    salida = (a.salida or raiz / f"materias/matematicas/moodle/{c['carpeta']}").resolve()
    (salida / "temas").mkdir(parents=True, exist_ok=True)
    cola = leer_cola(a.cola)
    if a.cola and not cola:
        print(f"Aviso: no pude leer filas de {a.cola}; los videos quedan como pendientes.")
    nombres = {t["id"]: t["titulo"] for t in temas}
    escritos, saltados = [], []

    def escribir(p: Path, texto: str):
        if p.exists() and not a.forzar:
            saltados.append(p.name)
            return
        p.write_text(texto, encoding="utf-8")
        escritos.append(p.name)

    escribir(salida / "temas" / "DX.md", dx_md(nota_dx))
    for t in temas:
        escribir(salida / "temas" / f"{t['id']}.md", tema_md(t, raiz, cola, a.juego, nombres, fuera))
    escribir(salida / "curso.md", curso_md(c, ["DX"] + [t["id"] for t in temas]))
    print(f"{c['nombre']}: {len(temas)} temas (+ diagnóstico)")
    print(f"Escritos: {', '.join(escritos) or 'ninguno'}")
    if saltados:
        print(f"Ya existían y no los toqué (usa --forzar para reescribir): {', '.join(saltados)}")
    print(f"Carpeta: {salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
