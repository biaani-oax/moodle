# Computación e IA

Curso de **Computación e IA por grados** (primaria, secundaria y bachillerato; después, profesionistas). La **IA es el eje** y avanza por etapas de hardware: solo CPU → GPU → ComfyUI → automatización y agentes. **Python** es la base (solo Python). También entran ofimática, sistemas operativos (Ubuntu), hardware básico con actividades, Inkscape y CAD básico. Concursos de programación en Python: a partir de 2027.

```
guias/{primaria,secundaria,bachillerato}/      guías por módulo (LaTeX, clase biaani-guia)
ejercicios/{primaria,secundaria,bachillerato}/ retos con pruebas automáticas (pytest) y problemas tipo juez (.in/.out)
examenes/{primaria,secundaria,bachillerato}/   exámenes prácticos (60–75 min)
  (dentro de cada nivel: base/ y, en secundaria y bachillerato, avanzado/ para concursos)
plantillas/                                 reto, proyecto con rúbrica y examen práctico
scripts/                                    verificadores (sin IA)
docs/                                       diagnóstico, mapa, investigación, CodeRunner y estado
CLAUDE.md                                   convenciones para generar módulos
```

**Áreas:** IA (eje), PY Python, SO sistemas operativos, HW hardware, OF ofimática, DIS Inkscape y CAD, AV concursos.

## Dónde está cada cosa
- **Mapa por grados, etapas de IA y rutas mínimas:** `docs/fase-1-mapa-curricular.md` (borrador por aprobar).
- **Preguntas de la Fase 0 y supuestos:** `docs/fase-0-diagnostico.md`.
- **Investigación con fuentes:** `docs/investigacion.md`.
- **Moodle y CodeRunner:** `docs/moodle-coderunner.md`.
- **Decisiones y siguiente paso:** `docs/estado-consolidado.md`.
- **Módulo de muestra:** PY4 Funciones (guía base, 11 retos, uno de ellos con IA; página avanzada y 2 problemas tipo juez).

## Comandos (desde la raíz del repositorio)

```
# Guías (alumno y solucionario)
python tools/compilar.py materias/computacion-ia/guias/secundaria/base/PY4-guia.tex
python tools/compilar.py materias/computacion-ia/guias/secundaria/base/PY4-guia.tex --sol

# Verificar que lo que dice la guía es cierto (ejecuta el código de "¿Qué imprime?")
python materias/computacion-ia/scripts/verificar_guia.py materias/computacion-ia/guias/secundaria/base/PY4-guia.tex

# Verificar las soluciones de referencia de todos los retos
python materias/computacion-ia/scripts/verificar.py materias/computacion-ia/ejercicios --ref

# Revisar que las pruebas sí detectan una plantilla sin resolver
python materias/computacion-ia/scripts/verificar.py materias/computacion-ia/ejercicios --plantilla

# El alumno, desde la carpeta del módulo
cd materias/computacion-ia/ejercicios/secundaria/base/PY4
python -m pytest PY4-R01-precio-tianguis
```

Requiere LuaLaTeX y `latexmk` para las guías; Python 3.9+ y `pytest` para los retos (las pruebas de IA usan modelos de mentiras: no necesitan internet ni GPU); `transformers`, `diffusers` y `gradio` solo para las demos con modelos reales. Las figuras se guardan en SVG y `tools/compilar.py` las convierte a PDF con Inkscape o `rsvg-convert`.
