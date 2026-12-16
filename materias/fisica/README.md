# Física

Curso de Física por áreas (no por grado), con referencia SEP (Fase 6 de secundaria, 2.º grado, y MCCEMS en bachillerato) y la Olimpiada de Física de la SMF para la pista avanzada.

```
guias/fisica-1/{base,avanzado}/       guías por módulo (y prácticas experimentales)
ejercicios/fisica-1/{base,avanzado}/  ejercicios por nivel con banco de respuestas
examenes/fisica-1/{base,avanzado}/    exámenes de 60–75 min (y simulacros de olimpiada)
plantillas/   demo de las piezas de física y examen estilo olimpiada
latex/        biaani-fisica.sty (+ .lua): unidades, figuras SVG, hoja experimental, incisos
figuras/      imágenes de apoyo en SVG (las genera scripts/figuras.py)
scripts/      figuras.py (SVG) y verificar.py (pint + SymPy)
docs/         mapa curricular, investigación con fuentes y estado consolidado
CLAUDE.md     convenciones para generar módulos
```

**Dos pistas:** `base` = regularización (SEP y EXANI); `avanzado` = concursos (Olimpiada de Física).

## Comandos (desde la raíz del repo)

```
pip install pint sympy                                       # una vez
python3 materias/fisica/scripts/figuras.py                   # regenera los SVG
python3 materias/fisica/scripts/verificar.py materias/fisica/*/fisica-1/*/*.tex materias/fisica/plantillas/*.tex
python tools/compilar.py materias/fisica/guias/fisica-1/base/MRU1-guia.tex          # alumno
python tools/compilar.py materias/fisica/guias/fisica-1/base/MRU1-guia.tex --sol    # solucionario
```

Para compilar hace falta LuaLaTeX con `siunitx`, `tcolorbox`, `exam` y, para las figuras, `rsvg-convert` (paquete `librsvg2-bin`) o Inkscape.

## Estado

Fases 0–4 del prompt corridas como borrador (ver `docs/estado-consolidado.md`). Módulo de muestra **MRU1** completo y compilado; 34 de 34 respuestas verificadas por software.
