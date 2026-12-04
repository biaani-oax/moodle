# Matemáticas

Curso de nivelación organizado por áreas (no por grado), con referencia SEP (Fase 6 de secundaria y MCCEMS en bachillerato).

```
guias/matematicas-1/       guías de competencias (una por módulo)
ejercicios/matematicas-1/  guías-ejercicios en 3 niveles y su solucionario
examenes/matematicas-1/    exámenes de 60 a 75 min y su solucionario
plantillas/                demo de guía y plantilla de examen (clase `exam`)
scripts/                   extractor de respuestas (y, después, verificación con SymPy)
docs/                      ruta de la Fase 1 y estado consolidado de decisiones
```

## Dónde está cada cosa

- **Decisiones y ruta:** `docs/estado-consolidado.md` y `docs/fase-1-ruta-puente.md` (14 módulos: F1–F4 fracciones, S1–S3 signos, P1–P3 proporcionalidad, D1–D4 despeje; P4 opcional).
- **Clase y marca:** en `../_comun/latex/` (las usan todas las materias).
- **Fuente de verdad de cada problema:** macros dentro del `.tex` (`\respuesta`, `\verifica`, `\senuelo`).

## Comandos

Desde la raíz del repositorio:

```
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex --sol
python -I materias/matematicas/scripts/extraer_respuestas.py materias/matematicas/plantillas/*.tex > respuestas.csv
```

## Estado

La plantilla v0.2 está escrita, pero **falta compilarla** con LuaLaTeX en una máquina con TeX Live completo. El extractor sí está probado.
