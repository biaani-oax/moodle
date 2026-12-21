# CLAUDE.md: curso de Matemáticas Biaani

Este archivo resume las decisiones del curso para que Claude Code (o un chat nuevo) genere módulos con el mismo estilo. Si algo aquí contradice a Edgardo, manda Edgardo y se actualiza este archivo.

## Contexto
- **Academia:** Biaani (STEAM y maker space), Oaxaca. Dueño: Edgardo, domina las matemáticas y su enseñanza.
- **Alumnos:** secundaria y bachillerato; prioridad en **regularización** (ingreso base) y, como línea que Edgardo quiere desarrollar, **preparación para concursos** (OMMEB, OMM).
- **Tono:** divertido, con juego. El juego es el vehículo de la práctica, no un premio aparte.
- **Sesión:** 1 módulo = 1 sesión de 1.5 h. Grupo de hasta 6 alumnos (objetivo 5), grados mezclados, **ruta individual**: cada alumno avanza en su módulo.
- **Estructura de la sesión:** gancho 10 min · mini-clase 10–15 · práctica guiada ~40 · juego de recuperación 15 · semáforo 5.
- **Equipo en clase:** pintarrón, pantalla, proyector, una computadora por alumno, iPad con Pencil.

## Temario: 4 cursos, 3 etapas
Número y proporción · Álgebra y funciones · Geometría y trigonometría · Datos y azar. Antes de los 4 hay un nivel 0 común, Entrenamiento (primaria, IDs EN y N0–N1). Etapas de cada curso: Campamento base (básico, recuperar huecos), Explorador (intermedio, temario escolar) y Conquistador (concursos). La fuente de verdad es `temario/temario.yaml`; después de editarlo, correr `scripts/temario.py` y regenerar `docs/temario.md`. Vectores van en física; Python, IA y concursos de programación en computación-ia: no se meten en matemáticas.

## Dos pistas
| Pista | Para quién | Estándar de contenido | Formato |
|---|---|---|---|
| `base` | Regularización | SEP (Fase 5 y 6, MCCEMS) y exámenes Ceneval | Guías que enseñan solas, ejercicios con autocheck, examen de 60–75 min, simulacros de opción múltiple |
| `avanzado` | Concursos | Temario OMMEB y OMM | Resolución de problemas con discusión; exámenes con parte A (respuesta final), parte B (redacción) y prueba por equipos |

Los ejercicios de **base** se basan en la estandarización de la SEP y de Ceneval. Los de **avanzado** son originales "al estilo de" los concursos; se cita la fuente y se verifica la licencia antes de reproducir un problema oficial.

## Estructura de carpetas
```
materias/_comun/latex/            clase y marca compartidas (no duplicar)
materias/matematicas/
  guias/matematicas-1/{base,avanzado}/
  ejercicios/matematicas-1/{base,avanzado}/
  examenes/matematicas-1/{base,avanzado}/
  plantillas/   scripts/   docs/
```
**Nombres de archivos:** `<ID>-guia.tex`, `<ID>-ejercicios-n1.tex`, `<ID>-examen.tex` (ej.: `F3-guia.tex`). El solucionario se compila del mismo archivo con `-sol` y no se escribe aparte. Los IDs de los módulos están en `docs/fase-1-ruta-puente.md` y `docs/fase-1-mapa-completo.md`; el curso y la etapa de cada uno, en `temario/temario.yaml` (tabla en `docs/temario.md`). **Solo letras, números, espacios y `. _ -`** en los nombres.

## Cómo se compila
```
python tools/compilar.py materias/matematicas/guias/matematicas-1/base/F3-guia.tex          # alumno
python tools/compilar.py materias/matematicas/guias/matematicas-1/base/F3-guia.tex --sol    # solucionario
```
Requiere LuaLaTeX y `latexmk`. La clase `biaani-guia` usa Nunito y Space Mono si están instaladas; si no, cae a Fira Sans y DejaVu Sans Mono.

## Fuente de verdad de cada problema
Macros dentro del `.tex`:
- `\respuesta[forma bonita]{forma SymPy}`: línea en blanco para el alumno, respuesta en azul en el solucionario, y entra al banco de respuestas.
- `\verifica{expresión SymPy}`: el cálculo que Python compara con la respuesta.
- `\senuelo[forma bonita]{forma SymPy}`: respuesta de un **error típico**, solo aparece en el banco.
- Entornos `ejercicio[ID]` y `problema[ID]` con ID único (ej. `F3-E01`).
- `scripts/extraer_respuestas.py` convierte todo a CSV; la verificación con SymPy se hace sobre ese CSV. **La IA propone, el software verifica.**

## Reglas de contenido
1. **Nada genérico.** Contextos permitidos: mercado y tianguis; juegos y videojuegos; historia, mitos y leyendas (sin religiones actuales); ciencia y descubrimientos; datos curiosos del mundo; streaming, influencers, películas y caricaturas.
2. **Todo dato real lleva fuente.** Si no hay, se marca como ficticio o aproximado.
3. **Los personajes con derechos de autor** solo se mencionan en el texto; no se dibujan.
4. **Grado SEP:** si no está verificado, se escribe ⚠️ por verificar. No se inventa.
5. **Pedagogía:** poca exposición; ejemplo completo → ejemplo con huecos (`\borra{}`) → ejercicio; práctica intercalada solo después de práctica en bloque; repaso del 10 al 20 % de módulos anteriores (`\reciclado{F2}`); semáforo al final de cada guía.
6. **Concreto → pictórico → abstracto** donde aplique: fracciones con tiras (`\tira{n}{k}`), signos con fichas, despeje con balanza.
7. **Examen:** 60–75 min, 10–20 % de reactivos de módulos anteriores, variedad de procedimiento, razonamiento, modelación y comunicación, con tiempo y puntaje por reactivo.
8. **Marca:** colores y tipografías de la hoja de marca. Verde y naranja **nunca** como color de texto sobre hueso.

## Cómo trabajar con Edgardo
- Tiene TDAH: objetivos **tangibles y de corto plazo**; no dejarlo perfeccionar todo ni subir la complejidad sin necesidad.
- Dar **2 a 4 opciones** con costo y recomendación en cada decisión; marcar los supuestos con ⚠️.
- No regenerar documentos completos por cambios pequeños: dar el fragmento que cambia.
- Tono de colega, con los tecnicismos explicados en lenguaje común. Crítica constructiva; no darle siempre la razón.

## Git
- **Una rama por módulo:** `mat/F3-suma-fracciones`. Se fusiona a `main` cuando compila, pasa la verificación y se probó en clase.
- Mensajes de commit en español, cortos, con el ID del módulo.

## Estado
- Plantilla LaTeX v0.2: escrita, **falta compilarla** en una máquina con TeX Live completo.
- Siguiente paso: compilar el demo; después, el módulo de muestra **F3** (suma y resta de fracciones por equivalencia), que reemplaza al ejemplo viejo con mcm.
