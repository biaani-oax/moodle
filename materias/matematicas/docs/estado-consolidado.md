# Estado consolidado: curso de Matemáticas Biaani

## Fase 0: diagnóstico (aprobada el 2026-11-27)

### Contexto
- **Academia:** Biaani (STEAM y maker space), en Oaxaca.
- **Alumnos:** secundaria y bachillerato. La prioridad es recuperar huecos y que lo aprendido se retenga. Tono de juego.
- **Horario:** por ahora **solo sábados**, de 8 a 11, en bloques de 1.5 h; el alumno elige su bloque.
  - De lunes a jueves, de 16 a 18 (1.5 h de regularización + 30 min de reforzamiento con juegos de mesa, ajedrez y estrategia por turnos), solo se abrirá si el sábado se llena.
- **Grupos:** máximo 6 alumnos por sesión, con grados mezclados.
- **Ritmo:** 1 módulo por sesión de 1.5 h. El alumno avanza en clase (guía, explicación y dudas en tiempo real) y se lleva repaso y ejercicios.
  - Propuesta de Edgardo: 30 min de clase maestra al inicio (en revisión en la Fase 1).
- **Equipo:** pintarrón, pantalla, proyector, una computadora por alumno y iPad M1 con Pencil (explicaciones tipo *doodle* y clases en línea a futuro).
  - También: estaciones con GPU, Brother T4500DW, laminadora y láser (manipulables en MDF).
  - Cápsulas de video (las mismas que van a TikTok) como apoyo antes o a la mitad de la exposición.
- ⚠️ **Preparación (supuesto, sin confirmar):** de 5 a 10 h por módulo. La IA hace el borrador, SymPy verifica y Edgardo revisa.
- **LaTeX:** se parte de `biaani-guia.cls`, que ya existe.

### Decisiones
1. **Fase 1 acotada a los huecos críticos:** fracciones, signos, proporcionalidad y despeje, más un diagnóstico de entrada. Se empieza por ahí porque es común a todos los grados.
2. **Diagnóstico de entrada:** se crea uno nuevo, de 20 a 30 min, que asigna el módulo puente con el que empieza cada alumno.
3. **Examen por módulo:** de 60 a 75 min. El mismo archivo genera el examen y el solucionario.
4. **Simulacros de admisión:** dos rutas, ingreso a bachillerato e ingreso a universidad. El formato actual de cada examen está por verificar.
5. **Práctica espaciada y de recuperación:** va en un juego corto de 10 a 15 min sobre temas anteriores, dentro de la sesión o en el reforzamiento.
6. **Contextos de los problemas:** mercado y tianguis; juegos y videojuegos; historia, mitos y leyendas (sin religiones actuales); ciencia y descubrimientos; datos curiosos del mundo; streaming, influencers, películas y caricaturas.
   - Los datos reales llevan su fuente. Si no, se marcan como ficticios o aproximados.
   - Los personajes con derechos de autor solo se mencionan en el texto; no se dibujan en las figuras.

## Fase 1: ruta puente (aprobada el 2026-11-28)
- La ruta está en `claude/matematicas/fase-1-ruta-puente.md` y se aprobó tal cual:
  - 14 módulos: F1–F4 (fracciones), S1–S3 (signos), P1–P3 (proporcionalidad) y D1–D4 (despeje);
  - P4 (proporcionalidad inversa) es opcional;
  - un diagnóstico de 25 min que asigna el punto de entrada en cada familia.
- 1 módulo = 1 sesión de 1.5 h. Si el alumno no lo domina, en la siguiente sesión le toca un repaso; el módulo no se alarga.
- **Estructura de la sesión:**
  - gancho: 10 min;
  - mini-clase: 10–15 min;
  - práctica guiada: unos 40 min;
  - juego de recuperación: 15 min;
  - semáforo de autoevaluación: 5 min.
- **Ruta individual:** cada alumno avanza en su propio módulo y Edgardo circula resolviendo dudas.
  - Consecuencia: **la guía tiene que enseñar sola** (ejemplos resueltos con desvanecimiento y autochecks).
  - La mini-clase es por familia (F, S, P o D), para quien la necesite, o se sustituye con una cápsula de video.
  - El gancho y el juego de recuperación son grupales y mezclan temas.
- Las demás áreas solo tienen nombre; sus tablas se hacen después de probar los primeros módulos con alumnos.

## Fase 2: formatos y plantillas (v0.2 entregada el 2026-11-30, falta compilarla en la máquina de Edgardo)
- **Motor:** LuaLaTeX.
  - Alumno: `latexmk -lualatex archivo.tex`.
  - Solucionario: `latexmk -lualatex -jobname=archivo-sol archivo.tex`. Si el nombre termina en `-sol`, sale el solucionario; es el mismo `.tex`.
- **Archivos:**
  - `biaani-marca.sty`: colores, fuentes y comandos comunes;
  - `biaani.lua`: barajado y modo solucionario;
  - `biaani-guia.cls` v0.2: guía en media carta;
  - `examen-plantilla.tex`: clase `exam` en carta, con tiempo por reactivo y tabla de puntos.
- **Fuente de verdad:** macros dentro del `.tex`.
  - `\respuesta[forma bonita]{forma SymPy}`, `\verifica{cálculo SymPy}` y `\senuelo[...]{...}` (error típico).
  - `scripts/extraer_respuestas.py` lo convierte a CSV, agrupado por ID del ejercicio (`[F3-E01]`) o por `\question`.
- **Autocheck:** banco de respuestas desordenado (`\bancorespuestas`, con señuelos) en cada bloque, y un `codigosecreto` en el reto final.
- **Papel:** guías en media carta; exámenes en carta.
- **Entornos y comandos:**
  - entornos: `competencia`, `ejemplo`, `ejercicio[ID]`, `problema[ID]` y `codigosecreto`;
  - `\borra{}` hace el desvanecimiento;
  - `\reciclado{F2}` marca la práctica espaciada;
  - `\tira{n}{k}` dibuja una tira de fracciones en TikZ;
  - `\semaforo` es la autoevaluación.
- **Cambio que rompe compatibilidad:** la línea en blanco de la v0.1 ahora es `\hueco`, y `\respuesta` exige un argumento.
- **Figuras:** TikZ. Los SVG se exportan a PDF con `inkscape --export-type=pdf` y se incluyen como imagen.

## Ubicación en el repositorio `biaani-oax/moodle` (2026-12-04)
- Este documento y la ruta de la Fase 1 viven en `materias/matematicas/docs/`.
- Clase `biaani-guia.cls`, `biaani-marca.sty` y `biaani.lua` están en `materias/_comun/latex/` porque las usarán todas las materias.
- Demo de guía y plantilla de examen: `materias/matematicas/plantillas/`. Extractor: `materias/matematicas/scripts/`.
- Contenido por escribir (Fase 3): `materias/matematicas/{guias,ejercicios,examenes}/matematicas-1/`.
- Compilar: `python tools/compilar.py <archivo.tex> [--sol]` desde la raíz del repo.
- Las rutas `claude/matematicas/...` de arriba son las de la copia en el proyecto de Claude; el repo es ahora la copia de trabajo.

## Sesión 2026-12-04: dos pistas, investigación y mapa completo (borrador de Claude, por aprobar)
- **Dos pistas por tema:** `base` (regularización, estándar SEP y Ceneval; ingreso base) y `avanzado` (concursos y olimpiadas; lo que Edgardo quiere desarrollar). Carpetas `base/` y `avanzado/` dentro de `guias`, `ejercicios` y `examenes` de `matematicas-1`.
- **Documentos nuevos:**
  - `docs/investigacion-metodologias.md`: evidencia, formato OMMEB, referencias SEP y Ceneval, decisiones D1–D7 y lo que no se pudo verificar.
  - `docs/fase-1-mapa-completo.md`: 10 áreas con prerrequisitos, estado, sesiones y pista avanzada (Base ≈ 79 sesiones ENTRA, ruta puente incluida; Avanzado ≈ 36 módulos).
  - `CLAUDE.md` de la materia y `prompts/prompt-fisica.md` y `prompts/prompt-programacion.md` (en la raíz del repo).
- **Decisiones propuestas (revisables):**
  - Compensar la frecuencia semanal baja con 3 cuestionarios cortos en Moodle entre sábados (⚠️ hipótesis, no probada).
  - Grupo objetivo de 5.
  - Puerta de entrada a Avanzado: F1–F4, S1–S3 y D1–D2 dominados más un problema de selección.
  - Meta realista de Avanzado: piloto de 4 a 6 alumnos hacia una etapa estatal de OMMEB u OMM.
- **Corrección:** en la ruta puente se escribió que Pensamiento Matemático I era aritmético. El documento de progresiones de la SEP revisado hoy pone **PM I = estadístico y probabilístico** ⚠️ (verificar la versión que usa el plantel).
- **⚠️ Sin verificar:** grados SEP de geometría, estadística, probabilidad y física (el PDF de la Fase 6 no se pudo consultar); examen UABJO; comité de OMM/OMMEB en Oaxaca; licencias de problemas oficiales; lenguaje de la OMI (C++).
- **Siguiente paso (máx. 3):**
  1. Compilar el demo y la plantilla de examen (semana del 2026-12-07).
  2. Aprobar o recortar el mapa completo (lo único que importa ahora es la ruta puente de 14 sesiones).
  3. Escribir y probar el módulo F3 con alumnos reales.
