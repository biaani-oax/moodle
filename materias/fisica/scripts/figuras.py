#!/usr/bin/env python3
"""Genera las figuras SVG de física (sin dependencias: solo la biblioteca estándar).

Los datos de cada figura viven aquí, junto al dibujo, para que la figura y los ejercicios
usen los MISMOS números (los \\verifica de los .tex se escriben con estos valores).

Uso:  python3 materias/fisica/scripts/figuras.py          # escribe materias/fisica/figuras/*.svg
Después tools/compilar.py convierte cada SVG a PDF al compilar.

Estilo: trazos delgados, tipografía Nunito/Fira Sans en peso ligero, colores de la marca Biaani.
"""
from pathlib import Path

SALIDA = Path(__file__).resolve().parents[1] / "figuras"

# Colores de marca (biaani-marca.sty)
CARBON, HUESO, AZUL, VERDE, NARANJA = "#20201E", "#F4EBDC", "#4B49E8", "#8AB801", "#F16A3A"
VERDETINTA, NARANJATINTA, AZULTINTE = "#4F7000", "#B83C00", "#CFC7DF"
FUENTE = "Nunito, 'Fira Sans', 'DejaVu Sans', sans-serif"


def svg(ancho, alto, cuerpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}mm" height="{alto}mm" '
            f'viewBox="0 0 {ancho * 4} {alto * 4}" font-family="{FUENTE}" font-weight="300">\n'
            f'<defs><marker id="flecha" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs>\n'
            f'{cuerpo}</svg>\n')


def texto(x, y, t, tam=13, color=CARBON, anc="middle", peso=300, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{color}" text-anchor="{anc}" font-weight="{peso}" {extra}>{t}</text>\n'


def linea(x1, y1, x2, y2, color=CARBON, w=1.2, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}" {extra}/>\n'


def flecha(x1, y1, x2, y2, color=CARBON, w=2.0):
    return linea(x1, y1, x2, y2, color, w, 'marker-end="url(#flecha)"')


# ---------------------------------------------------------------- gráficas x-t / v-t
def grafica(series, xmax, ymax, dx, dy, xlab, ylab, ancho=110, alto=72, notas=()):
    """series: lista de (etiqueta, color, [(x, y), ...][, desfase de la etiqueta]). Devuelve el SVG completo."""
    W, H = ancho * 4, alto * 4
    izq, der, arr, aba = 58, 24, 22, 50
    pw, ph = W - izq - der, H - arr - aba
    X = lambda x: izq + pw * x / xmax  # noqa: E731
    Y = lambda y: arr + ph * (1 - y / ymax)  # noqa: E731
    c = f'<rect width="{W}" height="{H}" fill="white"/>\n'
    # cuadrícula
    x = 0
    while x <= xmax + 1e-9:
        c += linea(X(x), Y(0), X(x), Y(ymax), AZULTINTE, 0.8)
        c += texto(X(x), Y(0) + 18, f"{x:g}", 12)
        x += dx
    y = 0
    while y <= ymax + 1e-9:
        c += linea(X(0), Y(y), X(xmax), Y(y), AZULTINTE, 0.8)
        c += texto(X(0) - 8, Y(y) + 4, f"{y:g}", 12, anc="end")
        y += dy
    c += flecha(X(0), Y(0), X(xmax) + 14, Y(0), CARBON, 1.4)
    c += flecha(X(0), Y(0), X(0), Y(ymax) - 14, CARBON, 1.4)
    c += texto(X(xmax / 2), H - 10, xlab, 14)
    c += texto(16, Y(ymax / 2), ylab, 14, extra=f'transform="rotate(-90 16 {Y(ymax / 2):.1f})"')
    for serie in series:
        etq, color, pts = serie[:3]
        desfase = serie[3] if len(serie) > 3 else -10  # dónde va la etiqueta respecto al último punto
        d = " ".join(f"{'M' if k == 0 else 'L'}{X(px):.1f},{Y(py):.1f}" for k, (px, py) in enumerate(pts))
        c += f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.6" stroke-linecap="round"/>\n'
        for px, py in pts:
            c += f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="3.2" fill="{color}"/>\n'
        lx, ly = pts[-1]
        c += texto(X(lx) - 6, Y(ly) + desfase, etq, 14, color, "end", 600)
    for (nx, ny, t) in notas:
        c += texto(X(nx), Y(ny), t, 12, CARBON, "start")
    return svg(ancho, alto, c)


# ---------------------------------------------------------------- diagrama de movimiento
def diagrama_movimiento(posiciones, tiempos, etiqueta, ancho=110, alto=34):
    """Fotos estroboscópicas de un objeto con rapidez constante: un punto por foto, regla debajo."""
    W, H = ancho * 4, alto * 4
    izq, der = 30, 30
    xmax = max(posiciones)
    X = lambda x: izq + (W - izq - der) * x / xmax  # noqa: E731
    c = f'<rect width="{W}" height="{H}" fill="white"/>\n'
    yb = 70
    c += linea(X(0), yb, X(xmax), yb, CARBON, 1.4)
    for m in range(0, int(xmax) + 1):
        c += linea(X(m), yb, X(m), yb + (8 if m % 3 == 0 else 4), CARBON, 1)
        if m % 3 == 0:
            c += texto(X(m), yb + 24, f"{m} m", 12)
    for x, t in zip(posiciones, tiempos):
        # triciclo esquemático: caja + dos ruedas (no es un personaje: es un objeto genérico)
        c += f'<rect x="{X(x) - 13:.1f}" y="{yb - 30:.1f}" width="26" height="14" rx="3" fill="{AZULTINTE}" stroke="{AZUL}" stroke-width="1.4"/>\n'
        c += f'<circle cx="{X(x) - 8:.1f}" cy="{yb - 10:.1f}" r="5" fill="white" stroke="{CARBON}" stroke-width="1.2"/>\n'
        c += f'<circle cx="{X(x) + 8:.1f}" cy="{yb - 10:.1f}" r="5" fill="white" stroke="{CARBON}" stroke-width="1.2"/>\n'
        c += texto(X(x), yb - 38, f"t = {t:g} s", 12, AZUL)
    c += texto(W / 2, H - 8, etiqueta, 12, CARBON)
    return svg(ancho, alto, c)


# ---------------------------------------------------------------- diagrama de cuerpo libre
def dcl(fuerzas, titulo="", ancho=60, alto=60):
    """fuerzas: lista de (dx, dy, etiqueta, color) en unidades de dibujo (y hacia arriba)."""
    W, H = ancho * 4, alto * 4
    cx, cy = W / 2, H / 2
    c = f'<rect width="{W}" height="{H}" fill="white"/>\n'
    c += linea(18, cy + 22, W - 18, cy + 22, CARBON, 1.2)  # piso
    c += f'<rect x="{cx - 22}" y="{cy - 22}" width="44" height="44" rx="4" fill="{AZULTINTE}" stroke="{AZUL}" stroke-width="1.4"/>\n'
    c += f'<circle cx="{cx}" cy="{cy}" r="3" fill="{CARBON}"/>\n'
    for dx, dy, etq, color in fuerzas:
        x2, y2 = cx + dx, cy - dy
        c += flecha(cx, cy, x2, y2, color, 2.4)
        ox = 10 if dx > 0 else (-10 if dx < 0 else 12)
        oy = -8 if dy > 0 else (16 if dy < 0 else -8)
        c += texto(x2 + ox, y2 + oy, etq, 15, color, "start" if ox > 0 else "end", 500)
    if titulo:
        c += texto(W / 2, H - 8, titulo, 12)
    return svg(ancho, alto, c)


# ================================================================ datos de las figuras
# MRU1: triciclo de tamales (ficticio) a 1.5 m/s, foto cada 2 s.
TRICICLO_T = [0, 2, 4, 6, 8]
TRICICLO_X = [1.5 * t for t in TRICICLO_T]

# MRU1: carrera ficticia entre Ana (x = 4t) y Beto (x = 20 + 2t); se alcanzan en t = 10 s, x = 40 m.
ANA = [(t, 4 * t) for t in range(0, 15, 2)]
BETO = [(t, 20 + 2 * t) for t in range(0, 15, 2)]

# MRU1 avanzado: datos de la práctica (carrito de pilas), promedio de 3 tiempos por distancia.
CARRITO = [(0, 0), (1.02, 0.50), (1.98, 1.00), (3.05, 1.50), (3.96, 2.00)]


def todas():
    return {
        "MRU1-triciclo.svg": diagrama_movimiento(TRICICLO_X, TRICICLO_T,
                                                 "Una foto cada 2 s: el triciclo avanza lo mismo en cada intervalo"),
        "MRU1-carrera-xt.svg": grafica([("Ana", AZUL, ANA), ("Beto", NARANJATINTA, BETO, 22)],
                                       14, 60, 2, 10, "tiempo t (s)", "posición x (m)"),
        "MRU1-carrito-xt.svg": grafica([("carrito", VERDETINTA, CARRITO)],
                                       4.5, 2.5, 0.5, 0.5, "tiempo t (s)", "posición x (m)", ancho=100, alto=66),
        "DEMO-dcl.svg": dcl([(0, 70, "N", AZUL), (0, -70, "P = mg", CARBON),
                             (80, 0, "F", VERDETINTA), (-45, 0, "f", NARANJATINTA)],
                            "Caja jalada sobre el piso"),
    }


def main():
    SALIDA.mkdir(exist_ok=True)
    for nombre, contenido in todas().items():
        (SALIDA / nombre).write_text(contenido, encoding="utf-8")
        print("escribí", SALIDA / nombre)


if __name__ == "__main__":
    main()
