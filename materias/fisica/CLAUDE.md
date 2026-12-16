# CLAUDE.md: curso de Física Biaani

Resume las decisiones para que Claude Code (o un chat nuevo) genere módulos de física con el mismo estilo. Hereda todo lo de `materias/matematicas/CLAUDE.md` (sesión, pistas, contextos, pedagogía, marca, forma de trabajar con Edgardo); aquí solo va lo que cambia o se agrega. Si algo contradice a Edgardo, manda Edgardo.

## Contexto
- Fuente de diseño: `prompts/prompt-fisica.md`. Mapa: `docs/fase-1-mapa-curricular.md`. Estado: `docs/estado-consolidado.md`.
- **Pistas:** `base` (SEP 2.º de secundaria y MCCEMS/programas de Física de bachillerato; EXANI) y `avanzado` (Olimpiada de Física SMF: problemas de varios incisos, estimación de Fermi, análisis de datos con incertidumbre).
- **Equipo maker:** confirmar con Edgardo antes de planear un experimento nuevo.

## Archivos de un módulo `<ID>` (ej. MRU1)
```
guias/fisica-1/base/<ID>-guia.tex          guía que enseña sola
guias/fisica-1/base/<ID>-practica.tex      hoja experimental (si el tema la admite)
ejercicios/fisica-1/base/<ID>-ejercicios-n1.tex   10 ejercicios nivel 1
guias/fisica-1/avanzado/<ID>-avanzado.tex  página de olimpiada
examenes/fisica-1/base/<ID>-examen.tex     (cuando toque)
figuras/<ID>-*.svg                         generadas por scripts/figuras.py
```
El solucionario sale del mismo archivo con `--sol`.

## Preámbulo
```
\documentclass{biaani-guia}
\usepackage{biaani-fisica}
```
En exámenes: clase `exam` + `biaani-marca` + `biaani-fisica` (ver `plantillas/examen-olimpiada-plantilla.tex`).

## Unidades: son parte de la respuesta
- Texto: `\qty{1.5}{m/s}`, `\unit{km/h}`, `\qty{1.20 +- 0.05}{s}`. Punto decimal.
- `\respuesta[\qty{1.5}{m/s}]{1.5 m/s}`: la forma bonita es siunitx; la de máquina, **pint** (`m/s`, `km/h`, `m/s**2`, `N`, `J`, `W`, `min`, `h`). Ojo: en pint `t` es tonelada.
- `\verifica{12 m / (8 s)}`: el cálculo con sus unidades. Raíces como `**0.5`.
- Respuestas algebraicas: `\respuesta[\dfrac{d}{t}]{sym: d/t}\verifica{sym: ...}` (SymPy).
- **Orden obligatorio:** cada `\respuesta` o `\pista` va seguida de UN `\verifica` y de sus `\senuelo`. El verificador falla si falta.
- Señuelos = errores típicos de física: dividir al revés (s/m), multiplicar en vez de dividir, olvidar convertir km↔m o h↔s, olvidar la ida y vuelta, olvidar la posición inicial.
- Antes de hacer commit: `python3 materias/fisica/scripts/verificar.py <archivos>` debe terminar sin fallas.

## Figuras
- **Siempre SVG** en `figuras/`. Se generan con `scripts/figuras.py` (gráficas, diagramas de movimiento, diagramas de cuerpo libre); los números de la figura y los de los ejercicios salen del mismo lugar.
- Trazo delgado, Nunito/Fira Sans ligera, colores de marca. Personajes con derechos: solo se mencionan, nunca se dibujan.
- `\figura[width=...]{nombre}` en el `.tex`; `tools/compilar.py` convierte el SVG a PDF.

## Datos reales
- Todo dato real lleva su fuente en letra chica junto al ejercicio y en `docs/investigacion-fuentes.md`.
- Lo no verificado lleva `\porverificar` (solo se ve en el solucionario) y ⚠️ en los documentos.

## Pista avanzada
- Problemas originales "al estilo de" la olimpiada; no copiar problemas oficiales sin revisar la licencia.
- Formato: `problema` + `incisos` con `\inciso[pts]`; una estimación de Fermi y un problema de datos por página.

## Git
- El prompt pide una rama por módulo: `fis/MRU2-graficas`. Commits en español con el ID del módulo.
