# CLAUDE.md: curso de Programación Biaani

Resumen de decisiones para que Claude Code (o un chat nuevo) genere módulos con el mismo estilo. Si algo aquí contradice a Edgardo, manda Edgardo y se actualiza este archivo. Hereda todo lo de `../matematicas/CLAUDE.md` (contexto, sesión, reglas de contenido, cómo trabajar con Edgardo) salvo lo que se dice aquí.

## Qué es
**Python en Linux encaminado a usar IA** (Hugging Face: texto, voz y difusión). **Solo Python: nada de C++** (decisión de Edgardo, 2026-12-04; quizá en robótica). CAD y web quedan como OPCIONAL. Dos pistas:
| Pista | Para quién | Estándar | Formato |
|---|---|---|---|
| `base` | Escuela, trabajo y apps con IA | Utilidad + fundamentos (SEP ⚠️ sin verificar) | Guía que enseña sola + 10 retos con pytest + demo que se ve |
| `avanzado` | Concursos (omegaUp, Python 3.10+) | Syllabus IOI (sin C++) | 1–2 páginas por módulo + problemas con `casos/*.in/*.out` |

Mapa, IDs y ruta mínima: `docs/fase-1-mapa-curricular.md`. Estado: `docs/estado-consolidado.md`.

## Estructura y nombres
```
materias/programacion/
  guias/programacion-1/base/<ID>-guia.tex           guía base (portada, competencia, gancho, ejemplos, ¿Qué imprime?, retos, juego, semáforo)
  guias/programacion-1/base/figuras/*.svg           figuras SIEMPRE en SVG (el PDF se genera al compilar)
  guias/programacion-1/avanzado/<ID>-avanzado.tex   página avanzada (sin portada)
  ejercicios/programacion-1/base/<ID>/conftest.py   fixture `mod` (alumno.py o solucion.py)
  ejercicios/programacion-1/base/<ID>/<ID>-Rnn-nombre/{enunciado.md, alumno.py, solucion.py, test_<ID>_Rnn.py}
  ejercicios/programacion-1/avanzado/<ID>/AV-<ID>-Pnn-nombre/{enunciado.md, solucion.py, alumno.py, generar_casos.py, casos/}
  examenes/programacion-1/{base,avanzado}/<ID>-examen.tex
```
Solo letras, números y `. _ -` en los nombres. El archivo de pruebas lleva el ID para que no choque con otros.

## LaTeX
- `\documentclass{biaani-guia}` + `\usepackage{biaani-codigo}` (en `materias/_comun/latex/`).
- Código: `\begin{codigo}` (Python), `\begin{terminal}` (prompt `$`, Linux), `\begin{codigohuecos}` con `(*\borra{...}*)`; en línea `\py{...}` (no dentro de tablas ni de argumentos: ahí usa `\texttt`). El `.sty` también trae `codigocpp`, pero este curso no lo usa.
- Reto: `\begin{retocodigo}[PY4-R01]{Título} ... \verificacon{orden} \end{retocodigo}`.
- **¿Qué imprime?:** `\begin{ejercicio}[ID] \begin{codigo}...\end{codigo} Sale: \respuesta[\texttt{bonito}]{salida exacta}\senuelo[...]{...} \end{ejercicio}`. Varias líneas de salida se escriben separadas por ` | `. No uses `%`, `#` ni `_` en el segundo argumento de `\respuesta`.

## La IA propone, el software verifica (obligatorio antes de subir)
```
python materias/programacion/scripts/verificar_guia.py <guía.tex>                     # ¿Qué imprime? = salida real
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --ref        # soluciones pasan
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --plantilla  # plantillas fallan
python tools/compilar.py <guía.tex> && python tools/compilar.py <guía.tex> --sol
```
**Retos con IA:** el modelo entra como **parámetro** (`def opinion(texto, modelo)`); las pruebas le pasan un modelo de mentiras, así la calificación es determinista y no necesita internet ni GPU. El modelo real se usa en un `demo.py` que no se califica. Lo subjetivo (¿la imagen es buena?) va a la rúbrica, no a pytest. Ejemplo: `PY4-R11-ia-resenas`.

Reglas de pruebas: ejemplos del enunciado primero, un caso de orilla, una prueba que no se pase «a mano», mensajes en lenguaje del alumno. Casos avanzados: se generan con semilla fija y la salida se calcula de forma independiente a la solución.

## Contenido
- Contextos y fuentes: los de Matemáticas. Datos reales con fuente en `docs/investigacion.md` §5; lo inventado se marca **ficticio** en el enunciado.
- Cada módulo base trae su **pista avanzada** (aunque sea una fila) y, cuando se pueda, un puente a IA.
- Modelos: solo de Hugging Face con licencia revisada (ver `docs/fase-1-mapa-curricular.md` §3); se anota la licencia en el enunciado.
- Poca teoría: un ejemplo completo, uno con huecos, ¿qué imprime? y retos. Meta de la sesión visible (por ejemplo, «R01 a R06 en verde»).

## Git
Una rama por módulo (`prog/PY5-listas`); se fusiona a `main` cuando compila, pasa los verificadores y se probó en clase. Commits en español con el ID del módulo.
