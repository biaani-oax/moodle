# Programación y herramientas digitales

Curso de **programación sencilla y herramientas útiles para cualquier carrera** (Python, CAD, HTML/CSS/JS, Git) con una pista para **concursos** (OMI, en C++).

```
guias/programacion-1/{base,avanzado}/       guías por módulo (LaTeX, clase biaani-guia)
ejercicios/programacion-1/{base,avanzado}/  retos con pruebas automáticas (pytest) y problemas tipo juez (.in/.out)
examenes/programacion-1/{base,avanzado}/    exámenes prácticos (60–75 min, en computadora)
plantillas/                                 reto, proyecto con rúbrica y examen práctico
scripts/                                    verificadores (sin IA)
docs/                                       diagnóstico, mapa, investigación, CodeRunner y estado
CLAUDE.md                                   convenciones para generar módulos
```

**Dos pistas:** `base` = programar para la escuela y el trabajo (proyectos que se ven); `avanzado` = concursos (C++, temario tipo IOI).

## Dónde está cada cosa
- **Mapa y ruta mínima (9 sesiones):** `docs/fase-1-mapa-curricular.md` (borrador por aprobar).
- **Preguntas de la Fase 0 y supuestos:** `docs/fase-0-diagnostico.md`.
- **Investigación con fuentes:** `docs/investigacion.md`.
- **Moodle y CodeRunner:** `docs/moodle-coderunner.md`.
- **Decisiones y siguiente paso:** `docs/estado-consolidado.md`.
- **Módulo de muestra:** PY4 Funciones (guía base, 10 retos, página avanzada y 2 problemas en C++).

## Comandos (desde la raíz del repositorio)

```
# Guías (alumno y solucionario)
python tools/compilar.py materias/programacion/guias/programacion-1/base/PY4-guia.tex
python tools/compilar.py materias/programacion/guias/programacion-1/base/PY4-guia.tex --sol

# Verificar que lo que dice la guía es cierto (ejecuta el código de "¿Qué imprime?")
python materias/programacion/scripts/verificar_guia.py materias/programacion/guias/programacion-1/base/PY4-guia.tex

# Verificar las soluciones de referencia de todos los retos (Python y C++)
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --ref

# Revisar que las pruebas sí detectan una plantilla sin resolver
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --plantilla

# El alumno, desde la carpeta del módulo
cd materias/programacion/ejercicios/programacion-1/base/PY4
python -m pytest PY4-R01-precio-tianguis
```

Requiere LuaLaTeX y `latexmk` para las guías; Python 3.9+ y `pytest` para los retos; `g++` para la pista avanzada. Las figuras se guardan en SVG y `tools/compilar.py` las convierte a PDF con Inkscape o `rsvg-convert`.
