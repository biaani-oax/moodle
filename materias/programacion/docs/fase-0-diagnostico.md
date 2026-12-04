# Fase 0: diagnóstico (borrador de Claude, por aprobar)

**Curso de Programación y herramientas digitales Biaani** · 2026-12-04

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
| A. Windows 10/11, 8 GB RAM ⚠️ **(asumida)** | Python 3.12 + VS Code + pytest; Inkscape; CAD 3D en navegador. |
| B. Linux | Todo lo anterior sin costo; g++ ya incluido. |
| C. Equipos viejos (4 GB) o Chromebook | Python en navegador (por ejemplo, un servidor Jupyter en la academia); CAD solo en navegador. |

**Necesito:** sistema, RAM, si hay internet estable y si los alumnos pueden instalar programas.

### P3. ¿Hay alumnos que quieran concursar ya?
| Opción | Qué implica |
|---|---|
| A. No todavía; piloto de 2 a 4 el próximo año ⚠️ **(asumida)** | La pista avanzada se escribe por módulo (1–2 páginas) y se abre en serio cuando haya grupo. |
| B. Sí, ya hay 1 o 2 | Se adelanta AV1 (de Python a C++) y se inscriben en omegaUp. |

### P4. ¿Una edición o curso continuo?
| Opción | Qué implica |
|---|---|
| A. Continuo, por módulos, con entrada en cualquier momento ⚠️ **(asumida)** | Igual que Matemáticas: diagnóstico de entrada y ruta individual. |
| B. Edición cerrada (por ejemplo, 12 sábados) | Todos empiezan juntos; la ruta mínima se vuelve el temario. |

### P5. Horas totales que puedes ofrecer
| Opción | Qué implica |
|---|---|
| A. 9 sesiones (≈13.5 h): ruta mínima | Python base + una página + una pieza CAD + proyecto. |
| B. 18 sesiones (≈27 h): todo lo que ENTRA ⚠️ **(asumida como meta)** | Agrega datos, JS, Git y más CAD. |
| C. 18 + pista avanzada (≈13 módulos más) | Para quienes van a concursar. |

## Lo que asumí y dónde impacta
- Herramientas (Python 3.12, VS Code, pytest, Inkscape, CAD en navegador): `fase-1-mapa-curricular.md` §3.
- Avanzado en C++ desde AV1: `investigacion.md` §1.
- Calificación local con pytest antes de CodeRunner: `moodle-coderunner.md`.
