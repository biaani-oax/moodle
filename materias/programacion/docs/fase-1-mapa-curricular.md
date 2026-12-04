# Fase 1: mapa curricular y ruta mínima (borrador de Claude, por aprobar)

**Curso de Programación Biaani: Python hacia la IA** · versión 0.2 · 2026-12-04

**Cambios de la v0.2 (respuestas de Edgardo a la Fase 0):** las clases de programación serán en **Linux**; **solo Python** (C++ queda fuera, quizá en robótica); se conserva la autoevaluación; **todo se encamina a usar IA** (Hugging Face, modelos de voz y de difusión).

**Cómo leer las tablas:** 1 módulo = 1 sesión de 1.5 h. **Estado:** ENTRA (ruta completa), OPCIONAL o SALE. **SEP:** ⚠️ en todos, hasta revisar Cultura Digital (`investigacion.md` §3). **Pista avanzada:** lo que hace en ese mismo tema quien va a concursar (siempre en Python).

## 1. Ruta mínima: de cero a «mi primera app con IA»

**9 sesiones ≈ 13.5 h.** Termina con una demo propia que escucha, habla o dibuja.

| # | Módulo | Se lleva a casa |
|---|---|---|
| 1–5 | PY1 → PY5 (Python base) | ≈50 retos en verde |
| 6 | IA1 (un modelo es una función: texto) | Su clasificador de reseñas |
| 7 | IA2 (voz: escuchar y hablar) | Un audio dicho por la computadora y una transcripción |
| 8 | IA3 (imágenes por difusión) | Imágenes generadas desde su propio texto |
| 9 | IA4 (demo web con Gradio) | Su app con IA, abierta en el navegador |

> **Por qué así:** la IA es el gancho, pero sin funciones (PY4) y listas y diccionarios (PY5) el alumno solo copia y pega. Con PY1–PY5, cada modelo es «una función más» y su código se puede calificar solo.

## 2. Áreas y módulos

### PY · Python base (en Linux)
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| PY1 | Terminal de Linux, variables, tipos, `print`, `input` | — | ENTRA | Primer programa en 10 min; la terminal se usa todo el curso | 1 | Entrada/salida estándar como en un juez |
| PY2 | Condicionales y lógica | PY1 | ENTRA | Decisiones: precios, niveles, reglas de juego | 1 | Casos de orilla |
| PY3 | Ciclos `for` y `while` | PY2 | ENTRA | Repetir sin copiar; simular | 1 | Simulación y conteo |
| **PY4** | **Funciones** (incluye pasar un modelo como parámetro) | PY3 | ENTRA · **módulo de muestra** | Base de las pruebas automáticas y de cómo se usan los modelos | 1 | Recursión, lectura rápida, problemas con juez |
| PY5 | Listas y diccionarios | PY4 | ENTRA | Los modelos regresan listas de diccionarios (`[{"label": …, "score": …}]`) | 1 | Búsqueda binaria |
| PY6 | Cadenas y archivos (`with open`, `pathlib`) | PY5 | ENTRA | Guardar audios e imágenes generados; leer textos | 1 | Formatos de entrada |
| PY7 | Errores, entornos virtuales (`venv`) y `pip` | PY6 | ENTRA | Instalar bibliotecas de IA sin romper nada | 1 | — |

### IA · Inteligencia artificial con Hugging Face
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| IA1 | Un modelo es una función: `pipeline` de texto (sentimiento, resumen) | PY5 | ENTRA | El primer «wow» con 3 líneas; enseña entradas y salidas | 1 | Medir el tiempo de un modelo vs un algoritmo |
| IA2 | Voz: escuchar (Whisper) y hablar (texto a voz) | IA1, PY6 | ENTRA | Lo más atractivo; base de los videos de divulgación | 1 | Procesar una carpeta de audios en lote |
| IA3 | Imágenes por difusión (SD-Turbo con `diffusers`) | IA1, PY6 | ENTRA | Imágenes desde su propio texto; requiere GPU | 1 | Barrido de semillas y pasos: ¿qué cambia? |
| IA4 | Demo web con Gradio | IA2 o IA3 | ENTRA | Su app con IA en el navegador, para presumir | 1 | — |
| IA5 | Ética, datos y licencias de modelos | IA1 | ENTRA (15 min dentro de IA1–IA3) | Saber qué se puede usar, para qué y con qué permiso | — | — |
| IA6 | Proyecto: video divulgativo automático (guion → voz → imágenes) | IA2, IA3 | OPCIONAL | Une todo y sirve a los videos de Biaani | 2 | Pipeline reproducible con semillas |
| IA7 | Entrenar un clasificador pequeño (scikit-learn) | DA1, IA1 | OPCIONAL | Ver que un modelo «aprende» de datos | 1 | Validación cruzada |

### DA · Datos y gráficas
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| DA1 | Leer un CSV y graficarlo (matplotlib → **SVG**) | PY6 | ENTRA | Entender los datos con que se entrenan los modelos | 1 | Sumas prefijas |
| DA2 | pandas básico | DA1 | OPCIONAL | Para bachillerato que lo pida | 1 | — |

### Herramientas digitales (ya no son el centro)
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. |
|---|---|---|---|---|---|
| GIT1 | Git y publicar la demo (GitHub o Hugging Face Spaces) | IA4 | ENTRA (al final) | Su app queda en internet | 1 |
| WEB1–WEB2 | HTML y CSS | — | OPCIONAL | Gradio ya da la página; útil para personalizarla | 2 |
| CAD1 | 2D para corte láser en SVG (Inkscape) | — | OPCIONAL | Puente con el maker space (por ejemplo, cortar una imagen generada en IA3) | 1 |
| PC1 | Algoritmos sin computadora | — | OPCIONAL (gancho de PY1) | Para los más chicos | 1 |

**Ruta completa (ENTRA):** PY1–PY7 (7) + IA1–IA4 (4) + DA1 (1) + GIT1 (1) = **13 sesiones ≈ 19.5 h**. OPCIONAL: IA6 (2), IA7, DA2, WEB1–2, CAD1, PC1.

## 3. Herramientas

| Pieza | Elección | Nota |
|---|---|---|
| Sistema | **Linux** en las computadoras de programación | Distribución por confirmar ⚠️ (¿Ubuntu 24.04, como el servidor?) |
| Python | Python 3 del sistema + `venv` por curso | Nada de C++ |
| Editor | VS Code (o Thonny para los más chicos) | Corren `pytest` desde el editor |
| Pruebas | `pytest` + `scripts/verificar.py` | Autoevaluación sin IA |
| IA | `transformers`, `diffusers`, `torch`, `gradio` | Modelos de `huggingface.co` |
| GPU | Las estaciones con GPU de Biaani para IA3 (difusión) | ⚠️ confirmar modelo de tarjeta y memoria; en CPU, SD-Turbo es muy lento |

### Modelos propuestos (revisar licencia antes de usar en clase)
| Uso | Modelo | Licencia | ⚠️ |
|---|---|---|---|
| Sentimiento en español (IA1, reto PY4-R11) | `pysentimiento/robertuito-sentiment-analysis` | ⚠️ no revisada | Revisar licencia y tamaño |
| Voz a texto (IA2) | `zuazo/whisper-small-es` (Whisper small ajustado a español) | Apache-2.0 ✓ | — |
| Texto a voz (IA2) | `facebook/mms-tts-spa` | **CC-BY-NC 4.0** ✓ (no comercial) | Biaani cobra: confirmar si el uso en clase cuenta como comercial; alternativa a buscar con licencia abierta |
| Imagen por difusión (IA3) | `stabilityai/sd-turbo` (512 × 512, 1 paso) | Uso comercial con licencia de Stability ✓ | Revisar condiciones en stability.ai/license |

## 4. Autoevaluación con IA: cómo se califica sin que la IA califique

1. **El modelo entra como parámetro.** El alumno escribe `def opinion(texto, modelo)`, no llama al modelo directamente. Las pruebas le pasan un **modelo de mentiras** que siempre contesta lo mismo: la calificación es determinista, no necesita internet ni GPU, y corre en segundos (ver `PY4-R11-ia-resenas`).
2. **Lo que sí se puede medir de un modelo real se mide con números:** duración del audio, tamaño de la imagen, que el archivo exista, que la misma semilla dé la misma imagen.
3. **Lo que no se puede medir** (¿la imagen es bonita?, ¿la voz suena natural?) va a la rúbrica del proyecto y al semáforo, no a la calificación automática.

## 5. Pista avanzada (concursos, solo Python)

**Puerta de entrada:** PY1–PY5 dominados + un problema de selección en omegaUp (acepta Python 3.10+ ✓).

| ID | Tema | Prerrequisitos | Ses. |
|---|---|---|---|
| AV1 | Python para jueces: entrada/salida estándar, lectura rápida, límites de tiempo | PY5 | 1 |
| AV2 | Complejidad: contar operaciones, ¿cabe en 1 segundo? | AV1 | 1 |
| AV3 | Sumas prefijas y dos punteros | AV2 | 1 |
| AV4 | Ordenamiento y búsqueda binaria (`bisect`) | AV3 | 1 |
| AV5 | Recursión y backtracking (`sys.setrecursionlimit`) | AV4 | 1 |
| AV6 | Estructuras: `deque`, `heapq`, `set`, `dict` | AV4 | 1 |
| AV7 | Algoritmos voraces | AV6 | 1 |
| AV8 | Grafos: BFS y DFS | AV6 | 2 |
| AV9 | Programación dinámica (mochila, cuadrícula) | AV5 | 2 |
| AV10 | Matemáticas para concursos: mcd, criba, aritmética modular | AV2 | 1 |
| AV11 | Simulacro con subtareas | todo | 1 |

**Total:** ≈ 13 sesiones. ⚠️ La IOI solo acepta C++; si algún alumno llega a la selección nacional de la OMI, ese salto se planea aparte (por ejemplo, con robótica).

## 6. Diagnóstico de entrada (DX-PROG)
20 min en computadora: 6 retos con pytest, de PY1 a PY5. El alumno empieza en el **primer módulo cuyo reto falla**. Se repite al cerrar la ruta como «antes y después».
