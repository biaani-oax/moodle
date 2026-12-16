# moodle

Repositorio de contenido de **Biaani** (academia STEAM y maker space, Oaxaca) para la plataforma Moodle.

```
materias/            contenido por materia
  _comun/latex/      clase y marca compartidas por todas las materias (guías LaTeX)
  matematicas/       curso de Matemáticas
  fisica/            curso de Física (MRU1 de muestra, verificador con unidades)
  computacion-ia/    curso de Computación e IA por grados (IA, Python, ofimática, sistemas, hardware, diseño)
prompts/             prompts maestros para diseñar otras materias (física, programación)
servidor/            Moodle 5.3 en Docker para el servidor Ubuntu 24.04 (ver servidor/README.md)
marca/               submódulo → biaani-oax/biaani (logos, íconos y colores del kit de marca)
tools/               scripts generales (compilar)
```

Clonar con el submódulo de la marca (es privado; necesitas acceso a `biaani-oax/biaani`):

```
git clone --recurse-submodules https://github.com/biaani-oax/moodle.git
# si ya lo tenías clonado:
git submodule update --init
```

## Compilar un archivo LaTeX

Requiere LuaLaTeX y `latexmk` (TeX Live o MiKTeX) y Python 3. Para las figuras SVG, `rsvg-convert` o Inkscape.

```
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex          # PDF del alumno
python tools/compilar.py materias/matematicas/plantillas/demo-plantilla.tex --sol    # solucionario
```

El script añade `materias/_comun/latex` (y, si existen, `materias/<materia>/latex` y `figuras`) a `TEXINPUTS`, así cualquier guía o examen encuentra la clase, la marca y las macros de su materia. También convierte a PDF los SVG de `figuras/`.

## Nueva materia

Crea `materias/<materia>/` con `guias/`, `ejercicios/` y `examenes/` (cada una con subcarpeta `<materia>-1/{base,avanzado}`), igual que matemáticas, y reutiliza `materias/_comun/latex`.
