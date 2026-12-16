# Estado consolidado: curso de Computación e IA Biaani

## 2026-12-05: de «Programación» a «Computación e IA» (v0.3, borrador por aprobar)
- **La materia cambia de nombre:** `materias/programacion` → `materias/computacion-ia`. Edgardo prefiere un curso de **IA** con **Python como base**, más ofimática, sistemas operativos, hardware básico con actividades, Inkscape y CAD básico. Hay mucha demanda de «programación»; esto lo cubre y además prepara un curso para profesionistas.
- **Por grados:** carpetas `primaria/`, `secundaria/` y `bachillerato/` dentro de `guias`, `ejercicios` y `examenes`. Cada módulo se escribe una vez, en el nivel donde entra primero. PY4 quedó en `secundaria/`.
- **Equipo:** Ubuntu; GPUs RTX 4060 y dos RX 7600.
- **IA por etapas:** E1 CPU → E2 GPU → E3 ComfyUI → E4 automatización y agentes.
- **Concursos de programación (Python): 2027.** La pista avanzada de PY4 se conserva como muestra.
- **Rutas mínimas:** primaria 8 sesiones, secundaria 10, bachillerato 12 (ver el mapa §4).

## 2026-12-04 (tarde): Linux, solo Python, IA
- Clases en Linux; solo Python (C++ fuera, quizá en robótica); se conserva la autoevaluación; todo encaminado a IA.
- Reto `PY4-R11-ia-resenas`: el modelo entra como parámetro y las pruebas usan un modelo de mentiras.

## 2026-12-04 (mañana): Fases 0 a 4 del prompt en un solo paso
Como el prompt tiene puertas («espera mi apruebo»), **todo es borrador**.

### Decisiones vigentes (revisables)
1. **La IA propone, el software verifica:** pytest; modelo como parámetro con modelo de mentiras; casos `.in`/`.out`; «¿Qué imprime?» ejecutado; listas de cotejo y rúbrica para lo que no se puede medir.
2. **Código en guías con `listings`** (`_comun/latex/biaani-codigo.sty`).
3. **CodeRunner después:** primero `pytest` local (`moodle-coderunner.md`).
4. **Módulos compartidos entre niveles** para no escribir todo tres veces.

### Entregado
- `docs/`: diagnóstico con respuestas, mapa v0.3, investigación con fuentes (concursos, CodeRunner, modelos y licencias, GPUs, ComfyUI, Ollama), CodeRunner, este estado.
- Plantillas: `biaani-codigo.sty`, `plantillas/retos/`, `proyecto-plantilla.tex`, `examen-practico-plantilla.tex`.
- Módulo de muestra PY4 Funciones (secundaria): guía con puente a IA, 11 retos con pytest, página avanzada y 2 problemas tipo juez en Python.
- Verificadores `scripts/verificar.py` y `scripts/verificar_guia.py`.
- Arreglo en la plantilla compartida v0.2 (`\makeatother` que rompía la portada).

### Supuestos ⚠️
- Primaria = 4.º a 6.º; versión de Ubuntu (¿24.04?); ofimática con LibreOffice.
- RX 7600: sirve para Ollama; difusión y ComfyUI en ella sin probar.
- Licencias: `facebook/mms-tts-spa` es no comercial; SD-Turbo pide licencia de Stability para uso comercial.
- Grado SEP de cada módulo: sin verificar.

### Siguiente paso concreto (máx. 3)
1. Aprobar o recortar el mapa v0.3 (sobre todo las tres rutas mínimas).
2. Elegir el siguiente módulo de muestra: propongo **IA2 (platicar con un modelo local en CPU)**, porque sirve en los tres niveles y en el curso para profesionistas.
3. Instalar Ollama en una computadora sin GPU y medir qué tan rápido responde un modelo chico.
