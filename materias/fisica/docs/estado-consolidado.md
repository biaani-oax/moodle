# Estado consolidado: curso de Física Biaani

Primera corrida de `prompts/prompt-fisica.md` (2026-12-04), hecha de una sola vez a pedido de Edgardo. Las **puertas** del prompt ("espera mi apruebo") quedan abiertas: todo lo de abajo es **borrador por aprobar**, y donde el prompt pedía preguntar se tomó un supuesto marcado con ⚠️.

## Fase 0: diagnóstico (preguntas sin responder → supuestos)

| Pregunta del prompt | Supuesto usado ⚠️ |
|---|---|
| ¿Qué grados y semestres tienen los alumnos de física? | Secundaria 2.º (Física en Fase 6) y bachillerato de 1.º a 4.º semestre. |
| ¿Qué equipo y sensores hay? | Lo de matemáticas + carrito de pilas o con motor TT, cinta métrica y teléfono (cronómetro y cámara lenta). **Sin sensores** hasta confirmar. |
| ¿Qué examen de admisión presentan? | EXANI-I (ingreso a bachillerato) y EXANI-II (universidad); formato por verificar. |
| ¿Ya hay alumnos para la pista avanzada? | Todavía no; la pista avanzada se escribe igual (una página por módulo). |

## Fase 1: mapa curricular (borrador)
- `docs/fase-1-mapa-curricular.md`: 8 áreas (MED, movimiento, DIN, ENE/MOM/GRA, FLU, CAL, OND, ELE), cada módulo con ID, grado SEP, prerrequisitos, estado, razón, sesiones y **pista avanzada**.
- **Ruta mínima: 22 módulos, 24 sesiones.** Opcionales: 11 sesiones.
- **Ruta puente** enlazada a Matemáticas (G10, N5–N6, P1–P3, D1–D4, V1–V2) sin repetirla.
- Hallazgo clave: en secundaria la física está en **2.º** ✓; en el MCCEMS vive dentro de "Conservación de la energía…" ✓, pero muchos subsistemas siguen con su propio programa de Física ⚠️.

## Fase 2: formatos y plantillas (v0.1, compilada)
- `latex/biaani-fisica.sty` + `latex/biaani-fisica.lua`, encima de `biaani-guia.cls` v0.2 (no la duplica):
  - unidades con **siunitx** (`\qty{1.5}{m/s}`, `\qty{1.20 +- 0.05}{s}`), punto decimal;
  - `\figura{nombre}`: figuras **SVG** de `figuras/`, que `tools/compilar.py` convierte a PDF al compilar;
  - entornos `practica` (hipótesis, materiales, procedimiento, datos, análisis, conclusión), `estimacion`, `datos`, `pistaavanzada`;
  - `\tabladatos{columnas}{renglones}{encabezados}`, `incisos`/`\inciso[pts]`, `\porverificar`.
- Figuras: `scripts/figuras.py` genera los SVG (gráficas x–t, diagrama de movimiento, diagrama de cuerpo libre) con los **mismos datos** que usan los ejercicios. Se eligió SVG y no TikZ/pgfplots por la regla del proyecto "imágenes de apoyo siempre en SVG".
- `plantillas/demo-fisica.tex` (todas las piezas) y `plantillas/examen-olimpiada-plantilla.tex` (clase `exam`, carta, Parte I teórica + Parte II de datos, 3 h).
- De paso se corrigieron tres errores de la plantilla compartida que impedían compilar (ver "Cambios en `_comun`").

## Fase 3: módulo de muestra MRU1 (borrador)
- `guias/fisica-1/base/MRU1-guia.tex`: competencia, idea, ejemplo completo (Bolt), ejemplo con huecos (Minecraft), 4 ejercicios + banco, problema con gráfica x–t (carrera), código secreto (BOLT), pista avanzada y semáforo.
- `ejercicios/fisica-1/base/MRU1-ejercicios-n1.tex`: **10 ejercicios** con banco de respuestas y señuelos de errores típicos (dividir al revés, olvidar la ida y vuelta, olvidar la posición inicial…).
- `guias/fisica-1/base/MRU1-practica.tex`: práctica con carrito y cronómetro/cámara lenta del teléfono.
- `guias/fisica-1/avanzado/MRU1-avanzado.tex`: encuentro de colectivos (4 incisos), trampa de la rapidez media (con demostración verificada con SymPy), estimación de Fermi y análisis de datos con mínimos cuadrados e incertidumbre.
- **Verificador** `scripts/verificar.py`: pint para unidades y SymPy para álgebra. Revisa que cada respuesta tenga su `\verifica`, que coincidan en **dimensión y valor** (1 %), que la forma bonita `\qty{}{}` diga lo mismo, y que ningún señuelo sea igual a la respuesta. **34 de 34 respuestas verificadas.**

## Fase 4: paquete para el repo
- `CLAUDE.md`, `README.md`, `docs/` (mapa, investigación, este estado), `scripts/`, `plantillas/`, `latex/`, `figuras/`.

## Cambios en `_comun` (afectan también a Matemáticas)
1. `biaani-guia.cls` y `biaani-marca.sty` usaban `\makeatletter … \makeatother` dentro del propio archivo de clase/paquete; el `\makeatother` rompía todo lo definido después (la portada no compilaba). Se quitaron.
2. `\borra{}` en modo solucionario fallaba si el contenido tenía `$…$` dentro de una fórmula; ahora usa `\mbox`.
3. `tools/compilar.py`: agrega `materias/<materia>/latex` y `figuras` a TEXINPUTS y convierte los SVG a PDF (rsvg-convert o Inkscape).
Con esto **la demo y el examen de Matemáticas ya compilan** (antes "falta compilarla").

## Decisiones tomadas
- IDs por área con letras (MED, MRU, MUA, DIN, ENE, FLU, CAL, OND, ELE…), para no chocar con los de Matemáticas (F, S, P, D…).
- Respuestas de física **siempre con unidades** en la forma de máquina (`1.5 m/s`); las algebraicas llevan `sym:`.
- Figuras en SVG generadas por script; TikZ solo para piezas mínimas de la clase.

## Supuestos ⚠️
- Equipo maker disponible (carrito, motor TT). Grados y examen de admisión de los alumnos. Datos marcados `\porverificar`.
- Convocatoria de la olimpiada en Oaxaca (se usó la de Veracruz como modelo).

## Pendientes
- Edgardo: responder la Fase 0 y aprobar (o recortar) el mapa.
- Probar MRU1 con un alumno y ajustar tiempos.
- Rama por módulo: el prompt pide `fis/MRU1-…`; esta primera entrega va en una sola rama para consolidar todo.

## Siguiente paso concreto (máx. 3)
1. Leer el mapa y marcar ENTRA/SALE en 15 min.
2. Imprimir `MRU1-guia` y `MRU1-practica` y probarlas un sábado.
3. Siguiente módulo: **MRU2** (gráficas x–t y v–t), reusando `figuras.py`.
