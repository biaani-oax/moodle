# moodle

Repositorio de contenido de **Biaani** (academia STEAM y maker space, Oaxaca) para la plataforma Moodle.

```
materias/            contenido por materia
  _comun/latex/      clase y marca compartidas por todas las materias (guías LaTeX)
  matematicas/       curso de Matemáticas
tools/               scripts generales (compilar)
```

## Compilar un archivo LaTeX

Requiere LuaLaTeX y `latexmk` (TeX Live o MiKTeX) y Python 3.

```
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex          # PDF del alumno
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex --sol    # solucionario
```

El script añade `materias/_comun/latex` a `TEXINPUTS`, así cualquier guía o examen, esté en la carpeta que esté, encuentra la clase y la marca.

## Nueva materia

Crea `materias/<materia>/` con `guias/`, `ejercicios/` y `examenes/`, igual que matemáticas, y reutiliza `materias/_comun/latex`.
