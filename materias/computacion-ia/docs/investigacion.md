# Investigación y fuentes: Programación Biaani

Consultado el 2026-12-04. ✓ = visto en la fuente · ⚠️ = no verificado o fuente no disponible.

## 1. Concursos: ¿en qué lenguaje se compite?

| Hecho | Estado | Fuente |
|---|---|---|
| IOI 2025: «Each submitted solution must be written in C++»; se compila con `g++ -std=gnu++20 -O2` (GCC 13.3 o más nuevo). | ✓ | [IOI 2025 Contest Rules](https://ioi2025.bo/contest-rules), [Grading environment](https://ioi2025.bo/grading-environment) |
| IOI 2025: 2 días, 3 problemas en 5 h por día, 100 puntos por problema, con subtareas. | ✓ | [IOI 2025 Contest Rules](https://ioi2025.bo/contest-rules) |
| Temario oficial de la IOI (syllabus 2025): fundamentos de programación, recursión, estructuras de datos, algoritmos y complejidad, matemáticas discretas (conteo, grafos, árboles, probabilidad discreta). | ✓ | [IOI Syllabus 2025](https://ioinformatics.org/files/ioi-syllabus-2025.pdf) |
| omegaUp es la plataforma oficial de la OMI (desde 2011 según omegaUp; desde 2012 según un artículo en *Olympiads in Informatics*; discrepan). | ✓ | [omegaUp nonprofit](https://omegaup.github.io/nonprofit-web), [Dueñas y Avalos, 2024](https://ioinformatics.org/journal/v18_2024_167_174_Duenas.pdf) |
| OMIPS (primaria y secundaria) usa retos de **Karel**; «800 kids of ages 7 to 15». | ✓ | [omegaUp nonprofit](https://omegaup.github.io/nonprofit-web) |
| Selectivos estatales (ejemplo Guanajuato, OIEG 2025-2026): participan desde 5.º de primaria hasta preparatoria; etapas en línea de opción múltiple y preguntas abiertas, después exámenes prácticos. No dicen qué lenguajes se permiten. | ✓ | [OIEG convocatoria](https://www.cimat.mx/oieg/2025-2026/files/250901-convocatoria.pdf), [OIEG información general](https://www.cimat.mx/oieg/2025-2026/files/250901-informacion-general.pdf) |
| Olimpiada Hidalguense de Informática 2026 (bachillerato): registro y primer examen en la plataforma de la OMI; exámenes en omegaUp; sin temario publicado. | ✓ | [OHI bachillerato 2026](https://ohi.seph.gob.mx/vistas/convocatorias/OHIConvocatoriaBachillerato2026.pdf) |
| Lenguajes permitidos en la **OMI nacional**. | ⚠️ | No encontré la convocatoria vigente. Dado que la IOI es solo C++ y la OMI selecciona para la IOI, **C++ es la apuesta segura**. Confirmar en olimpiadadeinformatica.org.mx. |
| Comité de la OMI en Oaxaca y fechas de la etapa estatal. | ⚠️ | Pendiente. |

| omegaUp acepta Python 3 (3.10 o más nuevo), además de C, C++, Java y Karel. | ✓ | [omegaUp: referencia](https://omegaup.github.io/documentation/en/reference) |

**Decisión (Edgardo, 2026-12-04): solo Python.** La pista avanzada se entrena en omegaUp con Python. ⚠️ La IOI solo acepta C++: si un alumno llega a la selección nacional, ese salto se planea aparte (quizá con robótica).

## 2. Calificar código en Moodle: CodeRunner

| Hecho | Estado | Fuente |
|---|---|---|
| CodeRunner es un tipo de pregunta de Moodle que ejecuta el código del alumno contra casos de prueba. Lenguajes: Python3 (el que usamos), C, C++, Java, PHP, JavaScript (NodeJS), Octave y Matlab. | ✓ | [moodle.org/plugins/qtype_coderunner](https://moodle.org/plugins/qtype_coderunner), [documentación](https://docs.moodle.org/en/CodeRunner_question_type) |
| El código se ejecuta en un servidor aparte llamado **Jobe**; para producción se recomienda instalar uno propio y en una máquina dedicada. | ✓ | [moodle.org/plugins/qtype_coderunner](https://moodle.org/plugins/qtype_coderunner) |
| JobeInABox: imagen Docker lista (`docker run -d -p 4000:80 --name jobe trampgeek/jobeinabox:latest`); hay que agregar el puerto 4000 a «cURL allowed ports» en Moodle. | ✓ | [github.com/trampgeek/jobeinabox](https://github.com/trampgeek/jobeinabox) |
| Compatibilidad exacta de la última versión de CodeRunner con la versión de Moodle que se instale. | ⚠️ | Revisar en la página del plugin el día de la instalación. |

Detalle de instalación y cómo se traducen nuestros retos: `moodle-coderunner.md`.

## 3. SEP y bachillerato

| Hecho | Estado | Fuente |
|---|---|---|
| El MCCEMS tiene el recurso sociocognitivo **Cultura Digital** con progresiones propias. | ✓ (existe) / ⚠️ (contenido) | [Progresiones de Cultura Digital, SEMS](https://educacionmediasuperior.sep.gob.mx/work/models/sems/Resource/13634/1/images/Progresiones%20de%20aprendizaje%20-%20Cultura%20Digital.pdf) (el PDF no se pudo leer hoy) |
| Al menos un subsistema (UAS, plan 2024) tiene una materia **Pensamiento computacional** en 4.º semestre y Cultura Digital I–III. | ✓ (existe) / ⚠️ (contenido) | [UAS: Pensamiento computacional](https://dgep.uas.edu.mx/plan2024/escolarizada/programas/semestre4/PROGRAMA_ESTUDIO_PENSAMIENTO_COMPUTACIONAL_BACHUAS2024.pdf), [UAS: Cultura digital I](https://dgep.uas.edu.mx/plan2024/escolarizada/programas/semestre1/4%20Programa%20Cultura%20digital%20I%20(agosto%202024).pdf) |
| Fase 6 (secundaria): contenidos de tecnología o pensamiento computacional. | ⚠️ | No consultado. |
| Exámenes de admisión con reactivos de informática. | ⚠️ | No consultado. |

**Qué implica:** no hay un estándar SEP de programación tan claro como en Matemáticas. La pista base se guía por **utilidad** (proyectos que se ven) y por el temario de fundamentos de la IOI en su parte inicial. El grado SEP se escribe ⚠️ hasta revisar Cultura Digital.

## 4. IA con Hugging Face

| Hecho | Estado | Fuente |
|---|---|---|
| `stabilityai/sd-turbo`: texto a imagen en **1 paso** (`num_inference_steps=1`, `guidance_scale=0.0`) con `AutoPipelineForText2Image` de `diffusers`; 512 × 512; no escribe texto legible; el ejemplo usa GPU (`.to("cuda")`, `float16`). Uso comercial: «please refer to stability.ai/license». | ✓ | [Model card sd-turbo](https://huggingface.co/stabilityai/sd-turbo) |
| SDXL-Turbo: 1 paso basta; 2 a 4 pasos mejoran la calidad. | ✓ | [Diffusers: SDXL Turbo](https://huggingface.co/docs/diffusers/main/en/using-diffusers/sdxl_turbo) |
| `facebook/mms-tts-spa`: texto a voz en español con `pipeline("text-to-speech")` o `VitsModel`; **licencia CC-BY-NC 4.0** (no comercial); no es determinista (fijar semilla). | ✓ | [Model card mms-tts-spa](https://huggingface.co/facebook/mms-tts-spa) |
| `zuazo/whisper-small-es`: voz a texto en español con `pipeline("automatic-speech-recognition")`; Apache-2.0; WER 8.27 en Common Voice 13 (es). | ✓ | [Model card whisper-small-es](https://huggingface.co/zuazo/whisper-small-es) |
| `pysentimiento/robertuito-sentiment-analysis` (sentimiento en español, etiquetas POS/NEG/NEU). | ⚠️ | Licencia y tamaño no revisados. |
| Memoria de GPU necesaria para SD-Turbo y velocidad de Whisper small en CPU. | ⚠️ | Probar en las estaciones de Biaani. |

### Hardware de Biaani (RTX 4060 y RX 7600) y herramientas de etapa E2–E4

| Hecho | Estado | Fuente |
|---|---|---|
| ComfyUI: Windows, Linux y macOS; Python 3.12 a 3.14; NVIDIA con PyTorch CUDA 13.0 (`cu130`, serie 20 en adelante); AMD en Linux con ROCm 7.2; modo solo CPU con `--cpu` («slower»). | ✓ | [ComfyUI: requisitos](https://docs.comfy.org/installation/system_requirements) |
| Ollama: NVIDIA con compute capability 5.0+ y driver 550+ (la serie RTX 40 es 8.9); AMD en Linux con ROCm v7, y la **RX 7600 (gfx1102) sí aparece** en su lista; también usa Vulkan en AMD. Para forzar CPU, un ID de GPU inválido («-1»). | ✓ | [Ollama: hardware](https://docs.ollama.com/gpu) |
| La matriz nativa de ROCm 7.2.1 para Radeon y Ryzen en Linux **no lista la RX 7600** (sí Ubuntu 24.04.4). | ✓ | [ROCm: compatibilidad Radeon/Ryzen en Linux](https://rocm.docs.amd.com/projects/radeon-ryzen/en/latest/docs/compatibility/compatibilityryz/native_linux/native_linux_compatibility.html) |
| La guía de ComfyUI en ROCm no da lista de tarjetas; pide «ROCm-enabled PyTorch on a supported system». | ✓ | [ComfyUI en ROCm](https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/inference/comfy.html) |

**Implicación:** la RTX 4060 es la estación principal para difusión y ComfyUI. Las RX 7600 sirven seguro para chat con Ollama; difusión o ComfyUI en ellas se prueba antes de planearlo ⚠️.

## 5. Datos que usan los retos del módulo PY4

| Dato | Estado | Nota |
|---|---|---|
| Monedas mexicanas de 1, 2, 5 y 10 pesos en circulación. | ✓ (conocimiento común) | Fuente sugerida: Banco de México, «Monedas en circulación». |
| Regla gregoriana del año bisiesto (1582). | ✓ | Regla estándar del calendario gregoriano. |
| F = C × 9/5 + 32. | ✓ | Definición de las escalas. |
| Tonalpohualli: 13 números × 20 signos = 260 días; los nombres nahuas de los 20 signos. Rueda calendárica de 52 años = 18 980 días. | ✓ / ⚠️ ortografía | Fuente sugerida: *Arqueología Mexicana*, edición especial de calendarios. Verificar acentos de los nombres. |
| IVA general de 16 %. | ✓ | Ley del Impuesto al Valor Agregado, art. 1. |
| Precios del tianguis, vidas del videojuego, maratón de series, el sapo. | ficticio | Marcado así en cada enunciado. |
