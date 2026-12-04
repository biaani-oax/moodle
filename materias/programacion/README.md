# Programación: Python hacia la IA

Curso de **Python en Linux encaminado a usar IA** (Hugging Face: texto, voz e imágenes por difusión), con autoevaluación automática y una pista para **concursos** (omegaUp, también en Python). Solo Python.

```
guias/programacion-1/{base,avanzado}/       guías por módulo (LaTeX, clase biaani-guia)
ejercicios/programacion-1/{base,avanzado}/  retos con pruebas automáticas (pytest) y problemas tipo juez (.in/.out)
examenes/programacion-1/{base,avanzado}/    exámenes prácticos (60–75 min, en computadora)
plantillas/                                 reto, proyecto con rúbrica y examen práctico
scripts/                                    verificadores (sin IA)
docs/                                       diagnóstico, mapa, investigación, CodeRunner y estado
CLAUDE.md                                   convenciones para generar módulos
```

**Dos pistas:** `base` = Python y apps con IA que se pueden mostrar; `avanzado` = concursos (Python, temario tipo IOI).

## Dónde está cada cosa
- **Mapa y ruta mínima (9 sesiones, de cero a una app con IA):** `docs/fase-1-mapa-curricular.md` (borrador por aprobar).
- **Preguntas de la Fase 0 y supuestos:** `docs/fase-0-diagnostico.md`.
- **Investigación con fuentes:** `docs/investigacion.md`.
- **Moodle y CodeRunner:** `docs/moodle-coderunner.md`.
- **Decisiones y siguiente paso:** `docs/estado-consolidado.md`.
- **Módulo de muestra:** PY4 Funciones (guía base, 11 retos, uno de ellos con IA; página avanzada y 2 problemas tipo juez).

## Comandos (desde la raíz del repositorio)

```
# Guías (alumno y solucionario)
python tools/compilar.py materias/programacion/guias/programacion-1/base/PY4-guia.tex
python tools/compilar.py materias/programacion/guias/programacion-1/base/PY4-guia.tex --sol

# Verificar que lo que dice la guía es cierto (ejecuta el código de "¿Qué imprime?")
python materias/programacion/scripts/verificar_guia.py materias/programacion/guias/programacion-1/base/PY4-guia.tex

# Verificar las soluciones de referencia de todos los retos
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --ref

# Revisar que las pruebas sí detectan una plantilla sin resolver
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --plantilla

# El alumno, desde la carpeta del módulo
cd materias/programacion/ejercicios/programacion-1/base/PY4
python -m pytest PY4-R01-precio-tianguis
```

Requiere LuaLaTeX y `latexmk` para las guías; Python 3.9+ y `pytest` para los retos (las pruebas de IA usan modelos de mentiras: no necesitan internet ni GPU); `transformers`, `diffusers` y `gradio` solo para las demos con modelos reales. Las figuras se guardan en SVG y `tools/compilar.py` las convierte a PDF con Inkscape o `rsvg-convert`.
