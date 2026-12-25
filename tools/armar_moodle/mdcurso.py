"""Lectura de curso.md y tema.md, y conversión de su texto a HTML para Moodle.

Formato de los archivos:
  ---
  (datos en YAML: lo que Moodle pide y las piezas del tema)
  ---
  ## Título de un bloque de texto
  Texto en Markdown sencillo (párrafos, listas con - o 1., **negritas**, *cursivas*, [enlaces](https://...)).

Cualquier valor «-definir-» cuenta como pendiente: el script lo reporta y sigue.
Solo usa la biblioteca estándar y PyYAML (en Ubuntu: paquete python3-yaml).
"""
from __future__ import annotations

import html
import re
from pathlib import Path

try:
    import yaml
except ImportError as e:  # pragma: no cover
    raise SystemExit("Falta PyYAML. En Ubuntu: sudo apt install python3-yaml  (o: python3 -m pip install pyyaml)") from e

DEFINIR = "-definir-"


def pendiente(valor) -> bool:
    """True si el valor falta o dice «-definir-» (en cualquier parte del texto)."""
    if valor is None:
        return True
    if isinstance(valor, str):
        v = valor.strip()
        return v == "" or DEFINIR in v
    return False


def buscar_pendientes(obj, ruta="") -> list[str]:
    """Lista las rutas (campo.subcampo) cuyo valor dice «-definir-»."""
    salida = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            salida += buscar_pendientes(v, f"{ruta}.{k}" if ruta else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            salida += buscar_pendientes(v, f"{ruta}[{i}]")
    elif isinstance(obj, str) and DEFINIR in obj:
        salida.append(ruta)
    return salida


def leer_md(ruta: Path) -> tuple[dict, dict[str, str]]:
    """Devuelve (datos del encabezado YAML, {título de cada '## ': texto}).

    El texto antes del primer '## ' queda con la llave ''.
    """
    texto = Path(ruta).read_text(encoding="utf-8")
    datos: dict = {}
    cuerpo = texto
    if texto.startswith("---"):
        partes = texto.split("\n---", 1)
        if len(partes) != 2:
            raise ValueError(f"{ruta}: el encabezado empieza con --- pero no cierra con ---")
        crudo = partes[0][3:]
        cuerpo = partes[1].split("\n", 1)[1] if "\n" in partes[1] else ""
        try:
            datos = yaml.safe_load(crudo) or {}
        except yaml.YAMLError as e:
            raise ValueError(f"{ruta}: el encabezado YAML tiene un error: {e}") from e
        if not isinstance(datos, dict):
            raise ValueError(f"{ruta}: el encabezado debe ser una lista de campos (clave: valor)")
    bloques: dict[str, str] = {}
    actual = ""
    lineas: list[str] = []
    for linea in cuerpo.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", linea)
        if m and not linea.startswith("###"):
            bloques[actual] = "\n".join(lineas).strip()
            actual, lineas = m.group(1), []
        else:
            lineas.append(linea)
    bloques[actual] = "\n".join(lineas).strip()
    if not bloques.get(""):
        bloques.pop("", None)
    return datos, bloques


_ENLACE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def _en_linea(t: str) -> str:
    t = html.escape(t, quote=False)
    t = _ENLACE.sub(lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t


def md_a_html(texto: str) -> str:
    """Markdown sencillo → HTML. Párrafos, ### subtítulos, listas, negritas, cursivas y enlaces."""
    if not texto or not texto.strip():
        return ""
    salida: list[str] = []
    lista: str | None = None
    parrafo: list[str] = []

    def cerrar_parrafo():
        if parrafo:
            salida.append("<p>" + " ".join(_en_linea(x) for x in parrafo) + "</p>")
            parrafo.clear()

    def cerrar_lista():
        nonlocal lista
        if lista:
            salida.append(f"</{lista}>")
            lista = None

    for linea in texto.splitlines():
        s = linea.strip()
        if not s:
            cerrar_parrafo()
            cerrar_lista()
            continue
        m_tit = re.match(r"^#{3,6}\s+(.*)", s)
        m_ul = re.match(r"^[-*]\s+(.*)", s)
        m_ol = re.match(r"^\d+[.)]\s+(.*)", s)
        if m_tit:
            cerrar_parrafo()
            cerrar_lista()
            salida.append(f"<h4>{_en_linea(m_tit.group(1))}</h4>")
        elif m_ul or m_ol:
            cerrar_parrafo()
            tipo = "ul" if m_ul else "ol"
            if lista != tipo:
                cerrar_lista()
                salida.append(f"<{tipo}>")
                lista = tipo
            salida.append(f"<li>{_en_linea((m_ul or m_ol).group(1))}</li>")
        else:
            cerrar_lista()
            parrafo.append(s)
    cerrar_parrafo()
    cerrar_lista()
    return "\n".join(salida)


def raiz_repo(desde: Path) -> Path:
    """Sube carpetas hasta encontrar la raíz del repo (la que tiene materias/). Si no, devuelve `desde`."""
    p = Path(desde).resolve()
    for c in [p, *p.parents]:
        if (c / "materias").is_dir():
            return c
    return p if p.is_dir() else p.parent
