# Fase 0: diagnóstico (borrador de Claude, por aprobar)

**Curso de Computación e IA Biaani** (antes «Programación») · 2026-12-04

## Respuestas de Edgardo (2026-12-04)
- **P2:** las computadoras tienen Windows, pero **programación se dará en Linux** para que los alumnos aprendan ahí.
- **Lenguaje:** **solo Python**; nada de C++ (quizá después, en robótica).
- **Autoevaluación:** se conserva.
- **Rumbo:** **todo encaminado a usar IA** (Hugging Face, modelos de voz y de difusión).
- Siguen abiertas: P1, P3, P4 y P5 (se mantienen los supuestos de abajo).

## Respuestas de Edgardo (2026-12-05)
- **Ubuntu** en las computadoras. GPUs: una **RTX 4060** y dos **RX 7600**.
- **Por etapas:** primero solo CPU; luego GPU poco a poco hasta **ComfyUI**; scripts para automatizar procesos y crear agentes.
- **Cambio de enfoque:** más que programación, un curso de **Computación e IA** por grados (primaria, secundaria, bachillerato), con IA como eje, Python como base, y además ofimática, sistemas operativos, hardware básico, Inkscape y CAD básico. Concursos de programación hasta el próximo año.
- **P1 (edades) queda respondida en parte:** primaria, secundaria y bachillerato.

## Preguntas originales

El prompt pide una sola ronda de preguntas antes de proponer. Para no detener el trabajo, cada pregunta trae la opción que **asumí** (⚠️) para avanzar con el mapa y el módulo de muestra. Si eliges otra, solo cambian las partes marcadas.

## Decisiones heredadas de Matemáticas (no se preguntan)
1 módulo = 1 sesión de 1.5 h · grupos de hasta 6 (objetivo 5), grados mezclados, ruta individual · sábados 8–11 · gancho 10, mini-clase 10–15, práctica guiada ~40, juego 15, semáforo 5 · dominio: si no lo logra, repaso; el módulo no crece · poca explicación, mucha práctica · contextos no genéricos con fuente · plantilla `biaani-guia` · la IA propone, el software verifica.

## Preguntas

### P1. Edades y nivel previo
| Opción | Qué implica |
|---|---|
| A. Secundaria y bachillerato sin experiencia ⚠️ **(asumida)** | Se empieza en PY1; PC1 solo como gancho. |
| B. También primaria alta (5.º–6.º) | Hace falta la pista PC con bloques o Karel antes de Python. |
| C. Mezcla con algunos que ya programan | El diagnóstico DX los manda directo a PY4 o a la pista avanzada. |

### P2. Sistema operativo y equipo de las computadoras de los alumnos
| Opción | Qué implica |
|---|---|
| A. Windows 10/11, 8 GB RAM | Python 3.12 + VS Code + pytest; Inkscape; CAD 3D en navegador. |
| B. Linux ✓ **(elegida por Edgardo para programación)** | Python, pytest y las bibliotecas de IA sin costo; la terminal se aprende desde PY1. |
| C. Equipos viejos (4 GB) o Chromebook | Python en navegador (por ejemplo, un servidor Jupyter en la academia); CAD solo en navegador. |

**Necesito:** sistema, RAM, si hay internet estable y si los alumnos pueden instalar programas.

### P3. ¿Hay alumnos que quieran concursar ya?
| Opción | Qué implica |
|---|---|
| A. No todavía; piloto de 2 a 4 el próximo año ⚠️ **(asumida)** | La pista avanzada (en Python) se escribe por módulo y se abre en serio cuando haya grupo. |
| B. Sí, ya hay 1 o 2 | Se adelanta AV1 (Python para jueces) y se inscriben en omegaUp. |

### P4. ¿Una edición o curso continuo?
| Opción | Qué implica |
|---|---|
| A. Continuo, por módulos, con entrada en cualquier momento ⚠️ **(asumida)** | Igual que Matemáticas: diagnóstico de entrada y ruta individual. |
| B. Edición cerrada (por ejemplo, 12 sábados) | Todos empiezan juntos; la ruta mínima se vuelve el temario. |

### P5. Horas totales que puedes ofrecer
| Opción | Qué implica |
|---|---|
| A. 9 sesiones (≈13.5 h): ruta mínima | Python base + texto, voz, imágenes con IA + demo web. |
| B. 13 sesiones (≈19.5 h): todo lo que ENTRA ⚠️ **(asumida como meta)** | Agrega archivos, entornos, datos y Git. |
| C. 13 + pista avanzada (≈13 módulos más) | Para quienes van a concursar. |

## Lo que asumí y dónde impacta
- Herramientas (Linux, Python, VS Code, pytest, Hugging Face): `fase-1-mapa-curricular.md` §3.
- Pista avanzada en Python: `fase-1-mapa-curricular.md` §5.
- Calificación local con pytest antes de CodeRunner: `moodle-coderunner.md`.
