# Estado consolidado: curso de Programación Biaani

## 2026-12-04 (tarde): respuestas de Edgardo y v0.2
- **Linux** para las clases de programación (las computadoras traen Windows).
- **Solo Python.** Se quitó C++ de todo el curso: la pista avanzada y sus problemas tipo juez ahora son en Python (omegaUp acepta Python 3.10+ ✓). C++ quizá en robótica.
- **Autoevaluación:** se conserva y se extiende a la IA. El modelo entra como parámetro y las pruebas usan un modelo de mentiras (reto nuevo `PY4-R11-ia-resenas`).
- **Todo encaminado a IA:** nueva área IA (texto, voz con Whisper y texto a voz, imágenes con SD-Turbo, demo con Gradio). CAD y web pasan a OPCIONAL.
- **Ruta mínima (9 sesiones):** PY1–PY5 + IA1–IA4. **Ruta completa:** 13 sesiones.

## 2026-12-04 (mañana): Fases 0 a 4 en un solo paso (borrador de Claude, por aprobar)
Edgardo pidió correr el prompt de Programación y subir el resultado. Como el prompt tiene puertas («espera mi apruebo»), **todo es borrador**.

### Decisiones vigentes (revisables)
1. **Dos pistas:** `base` (Python y apps con IA que se pueden mostrar) y `avanzado` (concursos, en Python).
2. **Código en guías con `listings`** (`_comun/latex/biaani-codigo.sty`), sin `--shell-escape`.
3. **La IA propone, el software verifica:**
   - retos con `pytest` (`ejercicios/.../<ID>-Rnn-*/test_*.py`);
   - retos con IA: modelo como parámetro y modelo de mentiras en las pruebas;
   - problemas avanzados con casos `.in`/`.out` como un juez;
   - ejercicios «¿Qué imprime?» de las guías: el código se ejecuta y se compara con `\respuesta{}`.
4. **CodeRunner después:** primero `pytest` local; CodeRunner + Jobe cuando Moodle esté estable (`moodle-coderunner.md`). Los modelos reales nunca corren en Jobe.
5. **Git al final (GIT1)**, con motivo: publicar su demo.

### Entregado
- `docs/`: diagnóstico con respuestas, mapa v0.2, investigación con fuentes (IOI, omegaUp, CodeRunner, modelos de Hugging Face), CodeRunner, este estado.
- Plantillas: `biaani-codigo.sty`, `plantillas/retos/` (formato de reto), `proyecto-plantilla.tex` (rúbrica 4 × 3), `examen-practico-plantilla.tex` (70 min).
- Módulo de muestra PY4 Funciones: guía base con puente a IA, 11 retos con pytest (R11 con IA), página avanzada en Python y 2 problemas tipo juez.
- Verificadores: `scripts/verificar.py` y `scripts/verificar_guia.py`.
- Corrección en la plantilla compartida v0.2: un `\makeatother` dentro de la clase rompía la portada.

### Supuestos ⚠️
- Alumnos de secundaria y bachillerato sin experiencia; curso continuo por módulos.
- Distribución de Linux (¿Ubuntu 24.04?) y GPU de las estaciones (memoria para SD-Turbo).
- Licencias: `facebook/mms-tts-spa` es **no comercial** (CC-BY-NC); SD-Turbo pide revisar la licencia de Stability para uso comercial; `robertuito` sin revisar. Biaani cobra: confirmar qué cuenta como uso comercial.
- Grado SEP de cada módulo: sin verificar.
- Ortografía de los 20 signos del tonalpohualli: revisar con *Arqueología Mexicana*.

### Pendientes
- Escribir IA1 (primer módulo de IA) con retos de modelo como parámetro.
- Probar SD-Turbo y Whisper en las estaciones de Biaani (tiempo y memoria).
- Escribir PY1–PY3 y el diagnóstico DX-PROG.

### Siguiente paso concreto (máx. 3)
1. Aprobar o recortar el mapa v0.2.
2. Decir qué GPU tienen las estaciones y qué distribución de Linux.
3. Probar PY4 (con R11) en un sábado con 2 o 3 alumnos.
