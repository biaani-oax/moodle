# Matemáticas

Matemáticas en **4 cursos por eje** (Número y proporción · Álgebra y funciones · Geometría y trigonometría · Datos y azar), precedidos por un nivel 0 común, **Entrenamiento** (primaria). Cada curso tiene 3 etapas: **Campamento base** (básico), **Explorador** (intermedio) y **Conquistador** (concursos). Referencia SEP (Fase 6 de secundaria y MCCEMS en bachillerato).

```
guias/matematicas-1/{base,avanzado}/       guías de competencias (una por módulo)
ejercicios/matematicas-1/{base,avanzado}/  guías-ejercicios en 3 niveles y su solucionario
examenes/matematicas-1/{base,avanzado}/    exámenes de 60 a 75 min y su solucionario
plantillas/                                demo de guía y plantilla de examen (clase `exam`)
temario/temario.yaml                       temario de los 4 cursos (fuente de verdad) y pendientes.md
scripts/                                   extractor de respuestas y verificador del temario (temario.py)
docs/                                      mapas, investigación y estado consolidado
CLAUDE.md                                  convenciones para generar módulos
```

**Dos pistas:** `base` = regularización (estándar SEP y Ceneval); `avanzado` = concursos (OMMEB, OMM).

## Dónde está cada cosa

- **Temario de los 4 cursos:** `docs/temario.md` (se genera desde `temario/temario.yaml`; dice qué tema va en qué curso y etapa, prerrequisitos y cuáles son opcionales).
- **Mapa completo (10 áreas, base y avanzado):** `docs/fase-1-mapa-completo.md`. Sigue siendo la referencia de cada tema (grado SEP, razón); la organización en cursos ya es la del temario.
- **Investigación y fuentes:** `docs/investigacion-metodologias.md`.
- **Decisiones y ruta:** `docs/estado-consolidado.md` y `docs/fase-1-ruta-puente.md` (14 módulos: F1–F4 fracciones, S1–S3 signos, P1–P3 proporcionalidad, D1–D4 despeje; P4 opcional).
- **Clase y marca:** en `../_comun/latex/` (las usan todas las materias).
- **Fuente de verdad de cada problema:** macros dentro del `.tex` (`\respuesta`, `\verifica`, `\senuelo`).

## Comandos

Desde la raíz del repositorio:

```
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex --sol
python -I materias/matematicas/scripts/extraer_respuestas.py materias/matematicas/plantillas/*.tex > respuestas.csv
python -I materias/matematicas/scripts/temario.py                                        # verifica el temario
python -I materias/matematicas/scripts/temario.py --md > materias/matematicas/docs/temario.md   # regenera la tabla
```

## Estado

La plantilla v0.2 está escrita, pero **falta compilarla** con LuaLaTeX en una máquina con TeX Live completo. El extractor sí está probado.
