#!/usr/bin/env python3
"""Arma o actualiza un curso de Moodle desde curso.md y sus tema.md.

Uso (desde la raíz del repo moodle):
  python3 tools/armar_moodle/armar_curso.py revisar materias/matematicas/moodle/puente/curso.md
  python3 tools/armar_moodle/armar_curso.py plan    materias/matematicas/moodle/puente/curso.md
  python3 tools/armar_moodle/armar_curso.py subir   materias/matematicas/moodle/puente/curso.md            # en seco (no cambia nada)
  python3 tools/armar_moodle/armar_curso.py subir   materias/matematicas/moodle/puente/curso.md --aplicar  # de verdad
  python3 tools/armar_moodle/armar_curso.py subir   ... --solo-comandos     # imprime los comandos en vez de correrlos

Qué hace cada paso:
  revisar  lee los md, comprueba que estén bien escritos y lista lo que dice «-definir-».
  plan     arma el plan (qué secciones y actividades tendrá el curso) y lo muestra. No toca Moodle.
  subir    junta el plan y los archivos (PDF, videos, imagen) en un paquete, lo copia al servidor por SSH
           y corre tools/armar_moodle/aplicar_plan.php con el PHP de Moodle. Sin --aplicar, ese script
           solo dice qué cambiaría. Con --moodle-local RUTA corre en esta máquina (para un Moodle de prueba).

Es idempotente: cada curso y cada actividad lleva un número de identificación (idnumber) fijo; si ya existe,
se actualiza en lugar de duplicarse. Nunca borra secciones ni actividades que se agregaron a mano. Lo único
que quita son sus propias notas de «pendiente» cuando la pieza ya está lista.

Configuración del servidor en tools/armar_moodle/.env (no se sube a git; ver .env.ejemplo).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mdcurso import DEFINIR, buscar_pendientes, leer_md, md_a_html, pendiente, raiz_repo  # noqa: E402

AQUI = Path(__file__).resolve().parent
PHP_APLICAR = AQUI / "aplicar_plan.php"
VERSION_PLAN = 1

# Las cinco piezas de cada tema, en el orden en que aparecen en Moodle.
# Nombre y texto que ven los alumnos si el tema.md no trae otros.
PIEZAS = {
    "video": {
        "icono": "🎬",
        "nombre": "Video del tema",
        "texto": "Míralo antes de empezar la guía. Puedes pausarlo y verlo las veces que quieras.",
    },
    "guia": {
        "icono": "📄",
        "nombre": "Guía para imprimir",
        "texto": "Imprímela o pídela en la academia. Aquí resuelves los ejercicios con lápiz.",
    },
    "juego": {
        "icono": "🎮",
        "nombre": "Juego del tema",
        "texto": "Escribe aquí los resultados de tu guía, sube de nivel y enfrenta al jefe del tema.",
    },
    "terminal": {
        "icono": "💻",
        "nombre": "Terminal para practicar",
        "texto": "Escribe comandos y mira qué responde la computadora. Aquí no se descompone nada.",
    },
    "asistente": {
        "icono": "🤖",
        "nombre": "Asistente del tema",
        "texto": "Pregúntale cuando te atores. Te da pistas, nunca la respuesta.",
    },
}
ESTADOS = {"listo", "pendiente", "no-aplica"}
# Etapas del temario (temario.yaml): etiqueta que ven los alumnos en cada sección.
ETAPAS = {"entrenamiento": "Entrenamiento", "campamento": "Campamento base",
          "explorador": "Explorador", "conquistador": "Conquistador"}
EXT_VIDEO = {".mp4", ".webm", ".m4v", ".mov"}


# ---------------------------------------------------------------- utilidades

def slug(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def leer_env(ruta: Path) -> dict[str, str]:
    """Lee un .env sencillo (CLAVE=valor). Las variables del sistema tienen prioridad."""
    datos: dict[str, str] = {}
    if ruta.exists():
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            linea = linea.strip()
            if not linea or linea.startswith("#") or "=" not in linea:
                continue
            k, v = linea.split("=", 1)
            datos[k.strip()] = v.strip().strip('"').strip("'")
    for k in list(datos):
        if k in os.environ:
            datos[k] = os.environ[k]
    return datos


def sha256(ruta: Path) -> str:
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


class Problemas:
    """Junta errores (detienen la subida) y pendientes (solo se reportan)."""

    def __init__(self):
        self.errores: list[str] = []
        self.pendientes: list[str] = []

    def error(self, msg):
        self.errores.append(msg)

    def pendiente(self, msg):
        self.pendientes.append(msg)


# ---------------------------------------------------------------- lectura

def cargar(curso_md: Path, prob: Problemas):
    curso_md = Path(curso_md).resolve()
    datos, bloques = leer_md(curso_md)
    if datos.get("tipo") != "curso":
        prob.error(f"{curso_md.name}: falta 'tipo: curso' en el encabezado")
    for campo in ("idnumber", "nombre", "nombre_corto", "categoria", "temas"):
        if campo not in datos:
            prob.error(f"{curso_md.name}: falta el campo '{campo}'")
    for ruta in buscar_pendientes(datos):
        prob.pendiente(f"curso: {ruta}")
    for titulo, texto in bloques.items():
        if DEFINIR in texto:
            prob.pendiente(f"curso: texto «{titulo}»")
    carpeta = curso_md.parent / datos.get("carpeta_temas", "temas")
    temas = []
    vistos = set()
    for tid in datos.get("temas") or []:
        tid = str(tid)
        ruta = carpeta / f"{tid}.md"
        if tid in vistos:
            prob.error(f"curso: el tema {tid} aparece dos veces en 'temas'")
            continue
        vistos.add(tid)
        if not ruta.exists():
            prob.error(f"curso: el tema {tid} está en la lista pero no existe {ruta.relative_to(curso_md.parent)}")
            continue
        t_datos, t_bloques = leer_md(ruta)
        if str(t_datos.get("id")) != tid:
            prob.error(f"{ruta.name}: el campo id ({t_datos.get('id')}) no coincide con el nombre del archivo")
        if t_datos.get("tipo") != "tema":
            prob.error(f"{ruta.name}: falta 'tipo: tema'")
        if not t_datos.get("titulo"):
            prob.error(f"{ruta.name}: falta 'titulo'")
        piezas = t_datos.get("piezas") or {}
        for nombre in piezas:
            if nombre not in PIEZAS:
                prob.error(f"{ruta.name}: pieza desconocida '{nombre}' (válidas: {', '.join(PIEZAS)})")
        for nombre in PIEZAS:
            p = piezas.get(nombre) or {}
            est = p.get("estado", "pendiente")
            if est not in ESTADOS:
                prob.error(f"{ruta.name}: {nombre}.estado debe ser listo, pendiente o no-aplica (dice {est})")
        for r in buscar_pendientes(t_datos):
            prob.pendiente(f"{tid}: {r}")
        for titulo, texto in t_bloques.items():
            if DEFINIR in texto:
                prob.pendiente(f"{tid}: texto «{titulo}»")
        temas.append({"id": tid, "datos": t_datos, "bloques": t_bloques, "ruta": ruta})
    sobran = sorted(p.stem for p in carpeta.glob("*.md") if p.stem not in vistos)
    if sobran:
        prob.pendiente(f"curso: hay tema.md que no están en la lista 'temas' (no se suben): {', '.join(sobran)}")
    return datos, bloques, temas, curso_md


# ---------------------------------------------------------------- plan

def _ficha(etiquetas: list[tuple[str, str]]) -> str:
    """Fila de etiquetas de colores (usa las clases del tema de Moodle, sin colores escritos a mano)."""
    return " ".join(f'<span class="badge bg-{c} me-1">{t}</span>' for t, c in etiquetas)


def plan_curso(curso_md: Path, prob: Problemas) -> tuple[dict, dict[str, Path]]:
    datos, bloques, temas, curso_md = cargar(curso_md, prob)
    raiz = raiz_repo(curso_md.parent)
    idc = str(datos.get("idnumber", "sin-idnumber"))
    archivos: dict[str, Path] = {}  # nombre en el paquete → ruta local

    def archivo(rel, quien) -> str | None:
        if pendiente(rel):
            return None
        p = Path(rel)
        if not p.is_absolute():
            p = (raiz / rel) if (raiz / rel).exists() else (curso_md.parent / rel)
        if not p.exists():
            prob.pendiente(f"{quien}: no encuentro el archivo {rel}")
            return None
        nombre = f"{sha256(p)[:12]}-{slug(p.stem)}{p.suffix.lower()}"
        archivos[nombre] = p
        return nombre

    titulos = {t["id"]: t["datos"].get("titulo", t["id"]) for t in temas}

    # Sección 0: bienvenida
    mods0 = []
    pasos_entrar = bloques.get("Cómo entrar y moverte")
    if pasos_entrar:
        mods0.append({"idnumber": f"{idc}:bienvenida:entrar", "tipo": "label",
                      "intro": f"<h4>🚪 Cómo entrar y moverte</h4>{md_a_html(pasos_entrar)}"})
    asis = datos.get("asistente") or {}
    texto_asis = bloques.get("Tu asistente", "")
    if not pendiente(asis.get("url")):
        mods0.append({"idnumber": f"{idc}:bienvenida:asistente", "tipo": "url",
                      "nombre": f"🤖 {asis.get('nombre', 'Asistente del curso')}",
                      "intro": md_a_html(texto_asis), "url": asis["url"], "mostrar": "nueva"})
    elif texto_asis:
        mods0.append({"idnumber": f"{idc}:bienvenida:asistente", "tipo": "label",
                      "intro": f"<h4>🤖 Tu asistente</h4>{md_a_html(texto_asis)}"})
    if bloques.get("Avisos"):
        mods0.append({"idnumber": f"{idc}:bienvenida:avisos", "tipo": "label",
                      "intro": f"<h4>📢 Avisos</h4>{md_a_html(bloques['Avisos'])}"})
    # Mapa de temas: página generada
    filas = []
    for t in temas:
        d = t["datos"]
        req = [str(r) for r in (d.get("prerrequisitos") or [])]
        antes = ", ".join(req) or "ninguno"
        extra = " · <em>opcional</em>" if d.get("opcional") else ""
        filas.append(f"<tr><td><strong>{t['id']}</strong></td><td>{d.get('titulo', '')}{extra}</td>"
                     f"<td>{ETAPAS.get(d.get('etapa'), '')}</td><td>{d.get('familia', '')}</td><td>{antes}</td></tr>")
    mapa_html = (
        f"<p>{md_a_html(bloques.get('Mapa de temas', '')) or 'Estos son los temas del curso. Tu profe te dice en cuál empiezas.'}</p>"
        '<table class="table table-striped"><thead><tr><th>Tema</th><th>Qué aprendes</th><th>Etapa</th>'
        "<th>Familia</th><th>Antes necesitas</th></tr></thead><tbody>" + "".join(filas) + "</tbody></table>"
    )
    mods0.append({"idnumber": f"{idc}:bienvenida:mapa", "tipo": "page", "nombre": "🗺️ Mapa de temas",
                  "intro": "<p>Todos los temas del curso y qué necesitas antes de cada uno.</p>",
                  "contenido": mapa_html})

    secciones = [{"numero": 0, "nombre": datos.get("nombre_bienvenida", "Bienvenida"),
                  "resumen": md_a_html(bloques.get("Bienvenida", "")), "visible": True, "modulos": mods0}]
    quitar: list[str] = []

    # Una sección por tema
    for n, t in enumerate(temas, start=1):
        d, b, tid = t["datos"], t["bloques"], t["id"]
        base = f"{idc}:{tid}"
        etiquetas = []
        if d.get("etapa") in ETAPAS and datos.get("mostrar_etapa", True):
            etiquetas.append((ETAPAS[d["etapa"]], "info"))
        if d.get("familia"):
            etiquetas.append((d["familia"], "primary"))
        if d.get("opcional"):
            etiquetas.append(("Opcional", "warning"))
        req = [str(r) for r in (d.get("prerrequisitos") or [])]
        otros = {str(k): v for k, v in (d.get("nombres_prerrequisitos") or {}).items()}
        if req:
            nombres = [f"{r}" + (f" ({titulos.get(r) or otros[r]})" if (r in titulos or r in otros) else "") for r in req]
            etiquetas.append(("Antes: " + ", ".join(nombres), "secondary"))
        resumen = _ficha(etiquetas)
        for titulo in ("Qué vas a aprender", "Cómo trabajar este tema"):
            if b.get(titulo):
                resumen += f"<h4>{titulo}</h4>{md_a_html(b[titulo])}"
        mods = []
        piezas = d.get("piezas") or {}
        for nombre, defecto in PIEZAS.items():
            p = piezas.get(nombre) or {}
            est = p.get("estado", "pendiente")
            if est == "no-aplica":
                continue
            idn = f"{base}:{nombre}"
            nom_alumno = f"{defecto['icono']} {p.get('nombre') or defecto['nombre']}"
            if nombre == "juego" and not pendiente(p.get("jefe")):
                nom_alumno += f" · jefe: {p['jefe']}"
            intro = md_a_html(p.get("texto") or defecto["texto"])
            mod = None
            falta = []
            if est == "listo":
                ruta_arch = p.get("archivo")
                url = p.get("url")
                if nombre in ("video", "guia") and not pendiente(ruta_arch):
                    arch = archivo(ruta_arch, f"{tid}.{nombre}")
                    if arch:
                        mod = {"tipo": "resource", "archivo": arch,
                               "mostrar": "incrustar" if Path(arch).suffix in EXT_VIDEO else "abrir"}
                    else:
                        falta.append("el archivo no se encontró")
                elif nombre == "juego" and p.get("tipo") == "lti":
                    if pendiente(p.get("lti_tipo")) or pendiente(url):
                        falta.append("lti_tipo y url")
                    else:
                        mod = {"tipo": "lti", "url": url, "lti_tipo": p["lti_tipo"]}
                elif not pendiente(url):
                    mostrar = p.get("mostrar") or ("nueva" if nombre == "asistente" else "incrustar")
                    mod = {"tipo": "url", "url": url, "mostrar": mostrar}
                else:
                    falta.append("archivo o url")
            if mod:
                mod.update({"idnumber": idn, "nombre": nom_alumno, "intro": intro, "visible": True})
                mods.append(mod)
                quitar.append(f"{idn}:pendiente")
            else:
                motivo = p.get("falta") or (", ".join(falta) if falta else "estado: pendiente")
                prob.pendiente(f"{tid}: {nombre} sin publicar ({motivo})")
                mods.append({"idnumber": f"{idn}:pendiente", "tipo": "label", "visible": False,
                             "intro": f"<p>⏳ <strong>Pendiente · {nom_alumno}</strong>: {html_seguro(str(motivo))}. "
                                      "Esta nota solo la ve el profe; se quita sola cuando la pieza esté lista.</p>"})
        for i, ex in enumerate(d.get("extras") or [], start=1):
            idn = f"{base}:extra-{slug(str(ex.get('clave', i)))}"
            if ex.get("estado", "listo") != "listo":
                continue
            m = {"idnumber": idn, "nombre": ex.get("nombre", "Extra"), "intro": md_a_html(ex.get("texto", "")),
                 "visible": bool(ex.get("visible", True))}
            if ex.get("archivo"):
                arch = archivo(ex["archivo"], f"{tid}.extras")
                if not arch:
                    continue
                m.update({"tipo": "resource", "archivo": arch, "mostrar": ex.get("mostrar", "abrir")})
            elif ex.get("url") and not pendiente(ex.get("url")):
                m.update({"tipo": "url", "url": ex["url"], "mostrar": ex.get("mostrar", "nueva")})
            else:
                continue
            mods.append(m)
        notas = b.get("Notas para el profe")
        if notas:
            mods.append({"idnumber": f"{base}:notas-profe", "tipo": "label", "visible": False,
                         "intro": f"<h4>🧑‍🏫 Notas para el profe</h4>{md_a_html(notas)}"})
        nombre_sec = f"{tid} · {d.get('titulo', '')}"
        secciones.append({"numero": n, "nombre": nombre_sec, "resumen": resumen,
                          "visible": bool(d.get("visible", True)), "modulos": mods})

    ins = datos.get("inscripcion") or {}
    cat_partes = [c.strip() for c in str(datos.get("categoria", "")).split("/") if c.strip()]
    cat_ids = datos.get("categoria_idnumber") or [slug(c) for c in cat_partes]
    if isinstance(cat_ids, str):
        cat_ids = [cat_ids]
    imagen = archivo(datos.get("imagen"), "curso.imagen")
    plan = {
        "version": VERSION_PLAN,
        "origen": str(curso_md.relative_to(raiz)) if curso_md.is_relative_to(raiz) else curso_md.name,
        "categoria": [{"nombre": n, "idnumber": i} for n, i in zip(cat_partes, cat_ids)],
        "curso": {
            "idnumber": idc,
            "nombre": datos.get("nombre"),
            "nombre_corto": datos.get("nombre_corto"),
            "resumen": md_a_html(bloques.get("Resumen", "")),
            "fecha_inicio": None if pendiente(datos.get("fecha_inicio")) else str(datos["fecha_inicio"]),
            "fecha_fin": None if pendiente(datos.get("fecha_fin")) else str(datos["fecha_fin"]),
            "visible": bool(datos.get("visible", False)),
            "imagen": imagen,
            "idioma": datos.get("idioma", ""),
        },
        "inscripcion": {
            "manual": bool(ins.get("manual", True)),
            "autoinscripcion": bool(ins.get("autoinscripcion", False)),
            "clave_env": ins.get("clave_env") or f"CLAVE_{slug(str(datos.get('nombre_corto', idc))).upper().replace('-', '_')}",
        },
        "secciones": secciones,
        "quitar_pendientes": quitar,
    }
    return plan, archivos


def html_seguro(t: str) -> str:
    import html as _h
    return _h.escape(t)


# ---------------------------------------------------------------- salida

def mostrar_plan(plan: dict, archivos: dict[str, Path]):
    c = plan["curso"]
    print(f"Curso: {c['nombre']}  ({c['nombre_corto']}, idnumber {c['idnumber']})")
    print(f"  Categoría: {' / '.join(x['nombre'] for x in plan['categoria'])}")
    print(f"  Fechas: {c['fecha_inicio'] or '-definir-'} a {c['fecha_fin'] or 'sin fecha de fin'}"
          f" · visible para alumnos: {'sí' if c['visible'] else 'no'}")
    ins = plan["inscripcion"]
    print(f"  Inscripción: manual={'sí' if ins['manual'] else 'no'}, autoinscripción="
          f"{'sí (clave en ' + ins['clave_env'] + ')' if ins['autoinscripcion'] else 'no'}")
    print()
    for s in plan["secciones"]:
        oculto = "" if s["visible"] else "  [oculta]"
        print(f"[{s['numero']:>2}] {s['nombre']}{oculto}")
        for m in s["modulos"]:
            vis = "" if m.get("visible", True) else "  (solo profe)"
            nom = m.get("nombre") or " ".join(re.sub(r"<[^>]+>", " ", m["intro"]).split())[:70]
            extra = ""
            if m["tipo"] == "resource":
                extra = f"  ← {archivos[m['archivo']].name}"
            elif m["tipo"] in ("url", "lti"):
                extra = f"  → {m['url']}"
            print(f"      - {m['tipo']:<8} {nom}{extra}{vis}")
    print()
    total = sum(p.stat().st_size for p in archivos.values())
    print(f"Archivos que se subirían: {len(archivos)} ({total / 1e6:.1f} MB)")


def mostrar_problemas(prob: Problemas, detalle=True):
    if prob.errores:
        print("\nErrores (hay que corregirlos antes de subir):")
        for e in prob.errores:
            print(f"  ✗ {e}")
    if prob.pendientes:
        print(f"\nPendientes «-definir-» o piezas sin publicar: {len(prob.pendientes)}")
        if detalle:
            for p in prob.pendientes:
                print(f"  · {p}")
    if not prob.errores:
        print("\nSin errores de formato.")


# ---------------------------------------------------------------- subir

def armar_paquete(plan, archivos, destino: Path, env: dict):
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "archivos").mkdir(exist_ok=True)
    plan = json.loads(json.dumps(plan))
    ins = plan["inscripcion"]
    if ins["autoinscripcion"]:
        clave = os.environ.get(ins["clave_env"]) or env.get(ins["clave_env"], "")
        if not clave:
            print(f"Aviso: autoinscripción sin clave ({ins['clave_env']} no está en .env): quedará abierta sin clave.")
        ins["clave"] = clave
    for nombre, ruta in archivos.items():
        shutil.copy2(ruta, destino / "archivos" / nombre)
    (destino / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.copy2(PHP_APLICAR, destino / "aplicar_plan.php")
    for p in [destino, *destino.rglob("*")]:
        p.chmod(0o755 if p.is_dir() else 0o644)
    return destino


def subir(args, plan, archivos):
    env = leer_env(AQUI / ".env")
    seco = not args.aplicar
    bandera = " --seco" if seco else ""
    if args.moodle_local:
        php = env.get("MOODLE_PHP_LOCAL", "php")
        with tempfile.TemporaryDirectory(prefix="armar-moodle-") as tmp:
            paq = armar_paquete(plan, archivos, Path(tmp) / "paquete", env)
            cmd = [php, str(paq / "aplicar_plan.php"), "--moodle", args.moodle_local, "--plan", str(paq / "plan.json")]
            if seco:
                cmd.append("--seco")
            print("$ " + " ".join(shlex.quote(c) for c in cmd), flush=True)
            return subprocess.call(cmd)

    faltan = [k for k in ("MOODLE_SSH", "MOODLE_DIR") if not env.get(k)]
    if faltan and not args.solo_comandos:
        print(f"Falta en tools/armar_moodle/.env: {', '.join(faltan)} (copia .env.ejemplo a .env).")
        return 2
    ssh = env.get("MOODLE_SSH", "usuario@bln50")
    mdir = env.get("MOODLE_DIR", "/var/www/moodle")
    php = env.get("MOODLE_PHP", "php8.4")
    web = env.get("MOODLE_USUARIO_WEB", "www-data")
    rtmp = env.get("MOODLE_TMP", "/tmp")
    nombre_paq = f"armar-{slug(plan['curso']['idnumber'])}"
    local = Path(args.paquete or (Path(tempfile.gettempdir()) / nombre_paq))
    if local.exists():
        shutil.rmtree(local)
    armar_paquete(plan, archivos, local, env)
    remoto = f"{rtmp}/{nombre_paq}"
    q = shlex.quote
    pasos = [
        f"ssh {q(ssh)} {q('rm -rf ' + remoto)}",
        f"scp -r {q(str(local))} {q(ssh + ':' + remoto)}",
        f"ssh -t {q(ssh)} {q(f'sudo -u {web} {php} {remoto}/aplicar_plan.php --moodle {mdir} --plan {remoto}/plan.json{bandera}')}",
        f"ssh {q(ssh)} {q('rm -rf ' + remoto)}",
    ]
    if args.solo_comandos:
        print(f"# Paquete listo en {local}")
        print("# Corre estos comandos EN SECUENCIA (cada uno espera al anterior):")
        for p in pasos:
            print(p)
        return 0
    for p in pasos:
        print(f"$ {p}", flush=True)
        r = subprocess.call(p, shell=True)
        if r != 0:
            print(f"Se detuvo: el comando terminó con código {r}.")
            return r
    shutil.rmtree(local, ignore_errors=True)
    if seco:
        print("\nFue en seco: no cambió nada. Para aplicarlo agrega --aplicar.")
    return 0


# ---------------------------------------------------------------- main

def main(argv=None):
    ap = argparse.ArgumentParser(description="Arma un curso de Moodle desde curso.md y tema.md.")
    sub = ap.add_subparsers(dest="orden", required=True)
    for nombre, ayuda in (("revisar", "comprueba los md y lista pendientes"),
                          ("plan", "muestra lo que se crearía en Moodle (no toca nada)"),
                          ("subir", "copia al servidor y aplica (en seco si no pones --aplicar)")):
        p = sub.add_parser(nombre, help=ayuda)
        p.add_argument("curso", type=Path, help="ruta a curso.md")
        if nombre == "plan":
            p.add_argument("--json", type=Path, help="también guarda el plan en este archivo")
        if nombre == "subir":
            p.add_argument("--aplicar", action="store_true", help="hace los cambios de verdad")
            p.add_argument("--moodle-local", help="carpeta de un Moodle en esta misma máquina (pruebas)")
            p.add_argument("--solo-comandos", action="store_true", help="arma el paquete e imprime los comandos")
            p.add_argument("--paquete", help="carpeta local donde dejar el paquete")
    args = ap.parse_args(argv)

    prob = Problemas()
    try:
        plan, archivos = plan_curso(args.curso, prob)
    except (ValueError, OSError) as e:
        print(f"✗ {e}")
        return 2
    if args.orden == "revisar":
        mostrar_problemas(prob)
        return 1 if prob.errores else 0
    mostrar_plan(plan, archivos)
    mostrar_problemas(prob, detalle=(args.orden == "plan"))
    if args.orden == "plan":
        if args.json:
            args.json.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"Plan guardado en {args.json}")
        return 1 if prob.errores else 0
    if prob.errores:
        print("No subo nada mientras haya errores.")
        return 1
    return subir(args, plan, archivos)


if __name__ == "__main__":
    sys.exit(main())
