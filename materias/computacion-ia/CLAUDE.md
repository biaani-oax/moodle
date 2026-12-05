# CLAUDE.md: curso de Computación e IA Biaani

Resumen de decisiones para que Claude Code (o un chat nuevo) genere módulos con el mismo estilo. Si algo aquí contradice a Edgardo, manda Edgardo y se actualiza este archivo. Hereda todo lo de `../matematicas/CLAUDE.md` (contexto, sesión, reglas de contenido, cómo trabajar con Edgardo) salvo lo que se dice aquí.

## Qué es
**Curso de Computación e IA por grados** (primaria, secundaria, bachillerato; después profesionistas). **La IA es el eje** y va por etapas de hardware: E1 CPU → E2 GPU (RTX 4060, RX 7600) → E3 ComfyUI → E4 automatización y agentes. **Python es la base** (solo Python, nada de C++). También: ofimática, sistemas operativos (Ubuntu), hardware básico con actividades, Inkscape y CAD básico. Decisiones de Edgardo del 2026-12-04 y 2026-12-05.

| Pista | Para quién | Formato |
|---|---|---|
| `base` | Todos, por nivel | Guía que enseña sola + autoevaluación (pytest, listas de cotejo, código secreto) + algo que se puede mostrar |
| `avanzado` | Concursos de programación en Python (omegaUp), **a partir de 2027** | 1–2 páginas por módulo + problemas con `casos/*.in/*.out` |

Mapa, IDs y ruta mínima: `docs/fase-1-mapa-curricular.md`. Estado: `docs/estado-consolidado.md`.

## Estructura y nombres
Nivel = carpeta (`primaria/`, `secundaria/`, `bachillerato/`). Cada módulo se escribe **una vez**, en el nivel donde entra primero; los otros niveles lo reutilizan y solo se escribe aparte lo que cambia. Prefijos de ID: IA, PY, PC, SO, HW, OF, DIS, AV.
```
materias/computacion-ia/
  guias/secundaria/base/<ID>-guia.tex           guía base (portada, competencia, gancho, ejemplos, ¿Qué imprime?, retos, juego, semáforo)
  guias/secundaria/base/figuras/*.svg           figuras SIEMPRE en SVG (el PDF se genera al compilar)
  guias/secundaria/avanzado/<ID>-avanzado.tex   página avanzada (sin portada)
  ejercicios/secundaria/base/<ID>/conftest.py   fixture `mod` (alumno.py o solucion.py)
  ejercicios/secundaria/base/<ID>/<ID>-Rnn-nombre/{enunciado.md, alumno.py, solucion.py, test_<ID>_Rnn.py}
  ejercicios/secundaria/avanzado/<ID>/AV-<ID>-Pnn-nombre/{enunciado.md, solucion.py, alumno.py, generar_casos.py, casos/}
  examenes/secundaria/{base,avanzado}/<ID>-examen.tex
```
Solo letras, números y `. _ -` en los nombres. El archivo de pruebas lleva el ID para que no choque con otros.

## LaTeX
- `\documentclass{biaani-guia}` + `\usepackage{biaani-codigo}` (en `materias/_comun/latex/`).
- Código: `\begin{codigo}` (Python), `\begin{terminal}` (prompt `$`, Linux), `\begin{codigohuecos}` con `(*\borra{...}*)`; en línea `\py{...}` (no dentro de tablas ni de argumentos: ahí usa `\texttt`). El `.sty` también trae `codigocpp`, pero este curso no lo usa.
- Reto: `\begin{retocodigo}[PY4-R01]{Título} ... \verificacon{orden} \end{retocodigo}`.
- **¿Qué imprime?:** `\begin{ejercicio}[ID] \begin{codigo}...\end{codigo} Sale: \respuesta[\texttt{bonito}]{salida exacta}\senuelo[...]{...} \end{ejercicio}`. Varias líneas de salida se escriben separadas por ` | `. No uses `%`, `#` ni `_` en el segundo argumento de `\respuesta`.

## La IA propone, el software verifica (obligatorio antes de subir)
```
python materias/computacion-ia/scripts/verificar_guia.py <guía.tex>                     # ¿Qué imprime? = salida real
python materias/computacion-ia/scripts/verificar.py materias/computacion-ia/ejercicios --ref        # soluciones pasan
python materias/computacion-ia/scripts/verificar.py materias/computacion-ia/ejercicios --plantilla  # plantillas fallan
python tools/compilar.py <guía.tex> && python tools/compilar.py <guía.tex> --sol
```
**Retos con IA:** el modelo entra como **parámetro** (`def opinion(texto, modelo)`); las pruebas le pasan un modelo de mentiras, así la calificación es determinista y no necesita internet ni GPU. El modelo real se usa en un `demo.py` que no se califica. Lo subjetivo (¿la imagen es buena?) va a la rúbrica, no a pytest. Ejemplo: `PY4-R11-ia-resenas`.

Reglas de pruebas: ejemplos del enunciado primero, un caso de orilla, una prueba que no se pase «a mano», mensajes en lenguaje del alumno. Casos avanzados: se generan con semilla fija y la salida se calcula de forma independiente a la solución.

## Contenido
- Contextos y fuentes: los de Matemáticas. Datos reales con fuente en `docs/investigacion.md` §5; lo inventado se marca **ficticio** en el enunciado.
- Cada módulo base trae su **pista avanzada** (aunque sea una fila) y, cuando se pueda, un puente a IA.
- Modelos: con licencia revisada (`docs/investigacion.md` §4); se anota la licencia en el enunciado. Cada módulo de IA dice su **etapa** (E1–E4) y en qué equipo corre; nada de E2 o más sin probarlo antes en el equipo real.
- Primaria: casi sin código escrito; la IA se usa con criterio (IA3 ética va en todos los niveles).
- Poca teoría: un ejemplo completo, uno con huecos, ¿qué imprime? y retos. Meta de la sesión visible (por ejemplo, «R01 a R06 en verde»).

## Git
Una rama por módulo (`cia/PY5-listas`); se fusiona a `main` cuando compila, pasa los verificadores y se probó en clase. Commits en español con el ID del módulo.
