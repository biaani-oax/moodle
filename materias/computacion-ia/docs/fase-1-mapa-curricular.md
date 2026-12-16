# Mapa curricular: Computación e IA (borrador de Claude, por aprobar)

**Curso de Computación e IA Biaani** · versión 0.3 · 2026-12-05

## Cambios de la v0.3 (Edgardo, 2026-12-05)
- **Ya no es «curso de programación»: es «Computación e IA»**, por grados (primaria, secundaria y bachillerato). La **IA es el eje**; Python es la base; también entran ofimática, sistemas operativos, hardware básico con actividades, Inkscape y CAD básico.
- **Ubuntu** en las computadoras. GPUs: **una RTX 4060 y dos RX 7600**.
- **IA por etapas:** primero solo CPU, luego GPU poco a poco, hasta **ComfyUI** y **scripts para automatizar procesos y crear agentes**.
- **Concursos de programación (en Python): hasta el próximo año** (2027), para quien le guste programar.
- De aquí debe salir después un **curso para profesionistas** (administrativos, oficinistas, ingenieros).

**Cómo leer las tablas:** 1 módulo = 1 sesión de 1.5 h. **P / S / B** = primaria, secundaria, bachillerato: ● entra en ese nivel, ○ opcional, — no aplica. **Etapa:** E0 sin computadora, E1 CPU, E2 GPU, E3 ComfyUI, E4 automatización y agentes. **SEP:** ⚠️ en todo, sin verificar.

## 1. Estructura por grados

| Nivel | Para quién | Enfoque | Carpeta |
|---|---|---|---|
| Primaria | 4.º a 6.º ⚠️ (por confirmar) | Usar la computadora y la IA con criterio; crear cosas (cuentos, imágenes, voces); nada de código escrito, o muy poco | `primaria/` |
| Secundaria | 1.º a 3.º | Python base + IA en CPU + herramientas útiles | `secundaria/` |
| Bachillerato | 1.º a 6.º semestre | Lo de secundaria más rápido + GPU, ComfyUI, automatización y agentes | `bachillerato/` |
| Profesionistas (después) | Oficina e ingeniería | Se arma con módulos ya escritos: ofimática con IA, chat local, automatización, agentes | se decide después |

**Regla para no escribir todo tres veces:** cada módulo se escribe **una vez** en el nivel donde entra primero (por ejemplo, PY4 vive en `secundaria/`). Bachillerato lo reutiliza a mayor ritmo, y solo se escribe aparte lo que de verdad cambia.

## 2. Etapas de IA según el hardware

| Etapa | Qué corre | En qué equipo | Estado del equipo |
|---|---|---|---|
| **E1 · CPU** | Clasificar texto, voz a texto (Whisper chico), texto a voz, chat con un modelo chico (Ollama forzado a CPU), describir imágenes | Todas las computadoras | Sin drivers especiales |
| **E2 · GPU** | Imágenes por difusión (`diffusers`), chat con modelos más grandes | RTX 4060 (CUDA) primero; RX 7600 para chat con Ollama | RTX 4060 ✓ soportada por PyTorch/CUDA y Ollama. RX 7600: Ollama la lista ✓ (ROCm v7 o Vulkan), pero la matriz nativa de ROCm de AMD **no** ⚠️; probar antes de prometer difusión en ella |
| **E3 · ComfyUI** | Flujos de nodos para imagen (y video ⚠️) | RTX 4060 | ComfyUI pide Python 3.12–3.14 y en NVIDIA PyTorch `cu130` ✓; tiene modo `--cpu` (lento) para enseñar los nodos sin GPU ✓ |
| **E4 · Automatización y agentes** | Scripts que encadenan modelos; un modelo de lenguaje que usa funciones de Python como herramientas | CPU o GPU | ⚠️ por investigar al llegar ahí |

## 3. Áreas y módulos

### IA · Inteligencia artificial (eje)
| ID | Tema | Etapa | P | S | B |
|---|---|---|---|---|---|
| IA1 | ¿Qué es la IA? Juegos de clasificar, entrenar «a mano», errores del modelo | E0 | ● | ● | ● |
| IA2 | Platicar con un modelo local (Ollama en CPU): cómo pedir, cómo revisar | E1 | ● | ● | ● |
| IA3 | Ética, datos y licencias; ¿esto lo hizo una IA? | E0 | ● | ● | ● |
| IA4 | Un modelo es una función: texto con `pipeline` (sentimiento, resumen) | E1 | — | ● | ● |
| IA5 | Voz: escuchar (Whisper) y hablar (texto a voz) | E1 | ○ (demo guiada) | ● | ● |
| IA6 | Describir y clasificar imágenes en CPU | E1 | — | ● | ● |
| IA7 | Demo web con Gradio | E1 | — | ● | ● |
| IA8 | Imágenes por difusión con `diffusers` (SD-Turbo) | E2 | ○ (demo) | ● | ● |
| IA9 | Modelos de lenguaje más grandes en GPU; medir velocidad CPU vs GPU | E2 | — | ○ | ● |
| IA10 | ComfyUI: primer flujo de nodos (texto a imagen) | E3 | ○ (demo) | ● | ● |
| IA11 | ComfyUI: imagen a imagen, control y video ⚠️ | E3 | — | ○ | ● |
| IA12 | Automatizar: script que encadena modelos (guion → voz → imágenes) | E4 | — | ○ | ● |
| IA13 | Agentes: un modelo que llama funciones de Python | E4 | — | — | ● |

### PY · Python (la base)
| ID | Tema | Etapa | P | S | B |
|---|---|---|---|---|---|
| PC1 | Algoritmos sin computadora y con bloques | E0 | ● | ○ | — |
| PY1 | Terminal de Ubuntu, variables, `print`, `input` | E1 | — | ● | ● |
| PY2 | Condicionales | E1 | — | ● | ● |
| PY3 | Ciclos | E1 | — | ● | ● |
| **PY4** | **Funciones (incluye pasar un modelo como parámetro)** · módulo de muestra | E1 | — | ● | ● |
| PY5 | Listas y diccionarios (lo que regresan los modelos) | E1 | — | ● | ● |
| PY6 | Archivos: guardar audios, imágenes y textos | E1 | — | ○ | ● |
| PY7 | Entornos virtuales, `pip` y errores | E1 | — | ○ | ● |

### SO · Sistemas operativos
| ID | Tema | Etapa | P | S | B |
|---|---|---|---|---|---|
| SO1 | Ubuntu: escritorio, archivos y carpetas, instalar apps | E0 | ● | ● | ● |
| SO2 | La terminal sin miedo | E1 | — | ● | ● |
| SO3 | Cuentas, permisos y respaldos; Windows y Linux lado a lado | E1 | ○ | ○ | ● |
| SO4 | Instalar Ubuntu desde una USB | E1 | — | — | ○ |

### HW · Hardware básico (con actividades)
| ID | Tema | Etapa | P | S | B |
|---|---|---|---|---|---|
| HW1 | Partes de una computadora: desarmar y armar un equipo viejo | E0 | ● | ● | ● |
| HW2 | Memoria, disco y tarjeta de video: qué hace cada una y cómo se instala | E0 | ○ | ● | ● |
| HW3 | Arranque, BIOS y drivers (NVIDIA y AMD en Ubuntu) | E2 | — | ○ | ● |
| HW4 | Medir: temperatura, uso de memoria y de GPU (`nvidia-smi`) mientras corre un modelo | E2 | — | ○ | ● |

### OF · Ofimática
| ID | Tema | Etapa | P | S | B |
|---|---|---|---|---|---|
| OF1 | Documento con formato (LibreOffice Writer ⚠️ o el que elijas) | E0 | ● | ● | ○ |
| OF2 | Hoja de cálculo: fórmulas y gráficas | E0 | ○ | ● | ● |
| OF3 | Presentaciones que se entienden | E0 | ● | ● | ○ |
| OF4 | Hoja de cálculo para el trabajo: tablas dinámicas, validación | E0 | — | — | ● |
| OF5 | IA en la oficina: resumir, redactar y revisar con un modelo local | E1 | — | ○ | ● |

### DIS · Diseño: Inkscape y CAD básico
| ID | Tema | Etapa | P | S | B |
|---|---|---|---|---|---|
| DIS1 | Inkscape: vectores, formas y texto (SVG) | E0 | ● | ● | ● |
| DIS2 | Inkscape para corte láser | E0 | ○ | ● | ● |
| DIS3 | De imagen generada con IA a vector para láser (vectorizar) | E2 | ○ (demo) | ● | ● |
| DIS4 | CAD 3D básico e impresión (FreeCAD u Onshape ⚠️) | E0 | — | ○ | ● |

### AV · Concursos de programación (en Python; a partir de 2027)
Lista de 11 módulos (Python para jueces, complejidad, sumas prefijas, búsqueda binaria, recursión, estructuras, voraces, grafos, programación dinámica, matemáticas, simulacro) en la v0.2 de este documento; se retoma el próximo año. Juez: omegaUp (acepta Python 3.10+ ✓). ⚠️ La IOI solo acepta C++.

## 4. Ruta mínima por nivel (lo primero que se vende y se prueba)

| Nivel | Sesiones | Módulos | Se lleva a casa |
|---|---|---|---|
| Primaria | 8 | IA1, SO1, HW1, OF1, DIS1, IA2, IA3, proyecto | Un cuento ilustrado y narrado, hecho con apoyo de IA, y sabe qué hay dentro de una computadora |
| Secundaria | 10 | SO1–SO2, PY1–PY4, IA4, IA5, IA2, proyecto | Un programa propio que escucha o habla, con sus pruebas en verde |
| Bachillerato | 12 | SO2, PY1–PY5, IA4, IA5, IA7, IA8, IA10, proyecto | Una app con IA (Gradio) y su primer flujo en ComfyUI |
| Profesionistas (después) | ≈8 | SO1, OF2, OF4, OF5, IA2, IA3, IA12, proyecto | Automatizar una tarea real de su trabajo |

## 5. Autoevaluación (se conserva en todo)
| Tipo de módulo | Cómo se autoevalúa sin que la IA califique |
|---|---|
| Python | `pytest` y casos de entrada/salida (`scripts/verificar.py`) |
| Python con IA | El modelo entra como parámetro; las pruebas usan un modelo de mentiras (ver `PY4-R11-ia-resenas`) |
| Guías con código | «¿Qué imprime?»: el código se ejecuta y se compara (`scripts/verificar_guia.py`) |
| Ofimática | ⚠️ propuesta: un script que abre su hoja de cálculo y revisa fórmulas y resultados |
| SO y hardware | Lista de cotejo con evidencia (captura o salida de un comando) + código secreto |
| Diseño y proyectos con IA | Rúbrica corta (`plantillas/proyecto-plantilla.tex`) + semáforo; lo subjetivo nunca va a pytest |

## 6. Herramientas
| Pieza | Elección | Nota |
|---|---|---|
| Sistema | Ubuntu ✓ | Versión por confirmar ⚠️ (¿24.04 LTS?) |
| Python | `venv` por curso; Python 3.12 para ComfyUI | — |
| IA en CPU | `transformers`, Ollama (forzado a CPU) | Modelos chicos; ver licencias en `investigacion.md` §4 |
| IA en GPU | PyTorch con CUDA en la RTX 4060; ROCm o Vulkan en las RX 7600 | Probar las RX 7600 antes de planear difusión en ellas ⚠️ |
| ComfyUI | Instalación en la RTX 4060 | Modo `--cpu` para enseñar los nodos sin GPU |
| Ofimática | LibreOffice ⚠️ (o Google Docs / Microsoft 365, por decidir) | Depende de lo que pidan las escuelas y los trabajos |
| Diseño | Inkscape ✓ (SVG); FreeCAD u Onshape ⚠️ | El láser lee SVG |
