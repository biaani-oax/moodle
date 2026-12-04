# Estado consolidado: curso de Programación Biaani

## Sesión 2026-12-04: Fases 0 a 4 en un solo paso (borrador de Claude, por aprobar)

Edgardo pidió correr el prompt de Programación y subir el resultado. Como el prompt tiene puertas («espera mi apruebo»), **todo lo de esta sesión es un borrador**: las preguntas de la Fase 0 se respondieron con supuestos ⚠️ y cada decisión trae opciones para cambiarla.

### Decisiones tomadas (revisables)
1. **Dos pistas:** `base` (programar y usar herramientas para la escuela y el trabajo; proyectos que se ven) y `avanzado` (concursos; C++).
2. **Lenguaje de concurso: C++** (`g++ -std=gnu++20`), porque la IOI 2025 solo acepta C++ ✓. Python es la base; el salto es AV1.
3. **Ruta mínima de 9 sesiones:** PY1–PY5, WEB1–WEB2, CAD1, PI1. Ruta completa: 17 sesiones. Pista avanzada: ≈14.
4. **Código en guías con `listings`** (`_comun/latex/biaani-codigo.sty`), sin `--shell-escape`.
5. **La IA propone, el software verifica:**
   - retos con `pytest` (`ejercicios/.../<ID>-Rnn-*/test_*.py`);
   - problemas avanzados con casos `.in`/`.out` como un juez (Python y C++);
   - ejercicios «¿Qué imprime?» de la guía: el código se ejecuta y se compara con `\respuesta{}`.
6. **CodeRunner después:** primero `pytest` local; CodeRunner + Jobe cuando Moodle esté estable (`moodle-coderunner.md`).
7. **Git como módulo final (GIT1)**, con motivo: publicar su página.
8. **Herramientas CAD:** Inkscape (2D, SVG) para CAD1 y Onshape (navegador) para CAD2 ⚠️ hasta confirmar sistema e internet.

### Entregado
- `docs/`: diagnóstico (Fase 0), mapa y ruta (Fase 1), investigación con fuentes, CodeRunner, este estado.
- Plantillas (Fase 2): `biaani-codigo.sty`, `plantillas/retos/` (formato de reto con pruebas), `proyecto-plantilla.tex` (rúbrica de 4 × 3), `examen-practico-plantilla.tex` (70 min, parte en papel + parte en computadora). Compilan con LuaLaTeX.
- Módulo de muestra PY4 Funciones (Fase 3):
  - guía base `guias/programacion-1/base/PY4-guia.tex` (8 ejercicios «¿Qué imprime?» verificados, figura SVG);
  - 10 retos con pytest `ejercicios/programacion-1/base/PY4/`;
  - página avanzada `guias/programacion-1/avanzado/PY4-avanzado.tex` y 2 problemas tipo juez con soluciones en Python y C++.
- Verificadores: `scripts/verificar.py` y `scripts/verificar_guia.py`.
- Corrección en la plantilla compartida v0.2: un `\makeatother` dentro de la clase rompía la portada; ahora compila (guía, solucionario y examen).

### Supuestos ⚠️
- Alumnos de secundaria y bachillerato sin experiencia; computadoras con Windows y 8 GB; continuo por módulos.
- Lenguajes de la OMI nacional y su temario: no encontrados; se asume C++ por la IOI.
- Grado SEP de cada módulo: sin verificar (Cultura Digital del MCCEMS no se pudo leer).
- HyperFrames (JS2): no investigado.
- Ortografía de los 20 signos del tonalpohualli: revisar con *Arqueología Mexicana*.
- Las guías se compilaron aquí con Nunito y DejaVu Sans Mono (no había Space Mono); falta compilar en la máquina de Edgardo y revisar los íconos de portada (`marca/`, `iconos/`).

### Pendientes
- Responder la Fase 0 (sistema operativo de las compus y horas totales cambian el plan).
- Probar PY4 con alumnos reales y medir si 10 retos caben en 40 min de práctica guiada.
- Escribir PY1–PY3 (prerrequisitos de PY4) y el diagnóstico DX-PROG.

### Siguiente paso concreto (máx. 3)
1. Leer el mapa y decir «apruebo» o qué recortar (lo único urgente es la ruta mínima).
2. Confirmar sistema operativo y especificaciones de las computadoras.
3. Probar PY4 en un sábado con 2 o 3 alumnos.
