# CLAUDE.md: curso de Programación Biaani

Resumen de decisiones para que Claude Code (o un chat nuevo) genere módulos con el mismo estilo. Si algo aquí contradice a Edgardo, manda Edgardo y se actualiza este archivo. Hereda todo lo de `../matematicas/CLAUDE.md` (contexto, sesión, reglas de contenido, cómo trabajar con Edgardo) salvo lo que se dice aquí.

## Qué es
Programación sencilla y herramientas digitales útiles para cualquier carrera: **Python** (principal), CAD para fabricar (láser y 3D), HTML/CSS/JS y Git. Dos pistas:
| Pista | Para quién | Estándar | Formato |
|---|---|---|---|
| `base` | Escuela y trabajo | Utilidad + fundamentos (SEP ⚠️ sin verificar) | Guía que enseña sola + 10 retos con pytest + proyecto que se ve |
| `avanzado` | Concursos (OMI) | Syllabus IOI; **C++** (`g++ -std=gnu++20`) | 1–2 páginas por módulo + problemas con `casos/*.in/*.out` |

Mapa, IDs y ruta mínima: `docs/fase-1-mapa-curricular.md`. Estado: `docs/estado-consolidado.md`.

## Estructura y nombres
```
materias/programacion/
  guias/programacion-1/base/<ID>-guia.tex           guía base (portada, competencia, gancho, ejemplos, ¿Qué imprime?, retos, juego, semáforo)
  guias/programacion-1/base/figuras/*.svg           figuras SIEMPRE en SVG (el PDF se genera al compilar)
  guias/programacion-1/avanzado/<ID>-avanzado.tex   página avanzada (sin portada)
  ejercicios/programacion-1/base/<ID>/conftest.py   fixture `mod` (alumno.py o solucion.py)
  ejercicios/programacion-1/base/<ID>/<ID>-Rnn-nombre/{enunciado.md, alumno.py, solucion.py, test_<ID>_Rnn.py}
  ejercicios/programacion-1/avanzado/<ID>/AV-<ID>-Pnn-nombre/{enunciado.md, solucion.py, solucion.cpp, alumno.cpp, generar_casos.py, casos/}
  examenes/programacion-1/{base,avanzado}/<ID>-examen.tex
```
Solo letras, números y `. _ -` en los nombres. El archivo de pruebas lleva el ID para que no choque con otros.

## LaTeX
- `\documentclass{biaani-guia}` + `\usepackage{biaani-codigo}` (en `materias/_comun/latex/`).
- Código: `\begin{codigo}` (Python), `\begin{codigocpp}`, `\begin{terminal}`, `\begin{codigohuecos}` con `(*\borra{...}*)`; en línea `\py{...}` y `\cpp{...}` (no dentro de tablas ni de argumentos: ahí usa `\texttt`).
- Reto: `\begin{retocodigo}[PY4-R01]{Título} ... \verificacon{orden} \end{retocodigo}`.
- **¿Qué imprime?:** `\begin{ejercicio}[ID] \begin{codigo}...\end{codigo} Sale: \respuesta[\texttt{bonito}]{salida exacta}\senuelo[...]{...} \end{ejercicio}`. Varias líneas de salida se escriben separadas por ` | `. No uses `%`, `#` ni `_` en el segundo argumento de `\respuesta`.

## La IA propone, el software verifica (obligatorio antes de subir)
```
python materias/programacion/scripts/verificar_guia.py <guía.tex>                     # ¿Qué imprime? = salida real
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --ref        # soluciones pasan
python materias/programacion/scripts/verificar.py materias/programacion/ejercicios --plantilla  # plantillas fallan
python tools/compilar.py <guía.tex> && python tools/compilar.py <guía.tex> --sol
```
Reglas de pruebas: ejemplos del enunciado primero, un caso de orilla, una prueba que no se pase «a mano», mensajes en lenguaje del alumno. Casos avanzados: se generan con semilla fija y la salida se calcula de forma independiente a la solución.

## Contenido
- Contextos y fuentes: los de Matemáticas. Datos reales con fuente en `docs/investigacion.md` §4; lo inventado se marca **ficticio** en el enunciado.
- Cada módulo base trae su **pista avanzada** (aunque sea una fila).
- Poca teoría: un ejemplo completo, uno con huecos, ¿qué imprime? y retos. Meta de la sesión visible (por ejemplo, «R01 a R06 en verde»).

## Git
Una rama por módulo (`prog/PY5-listas`); se fusiona a `main` cuando compila, pasa los verificadores y se probó en clase. Commits en español con el ID del módulo.
