# Fase 1: mapa curricular y ruta mínima (borrador de Claude, por aprobar)

**Curso de Programación y herramientas digitales Biaani** · versión 0.1 · 2026-12-04

**Cómo leer las tablas:** 1 módulo = 1 sesión de 1.5 h. **Estado:** ENTRA (va en la ruta completa), OPCIONAL o SALE. **SEP:** ⚠️ en todos, hasta revisar Cultura Digital (ver `investigacion.md` §3). **Pista avanzada:** lo que hace en ese mismo tema quien va a concursar.

## 1. Ruta mínima (lo primero que se vende y se prueba)

**9 sesiones ≈ 13.5 h.** Termina con tres cosas que se pueden mostrar: un programa propio con pruebas, una página web y una pieza cortada en láser.

| # | Módulo | Se lleva a casa |
|---|---|---|
| 1–5 | PY1 → PY5 (Python base) | ≈50 retos en verde (10 por módulo) |
| 6–7 | WEB1, WEB2 (HTML y CSS) | Su página «quién soy» |
| 8 | CAD1 (2D para láser, SVG) | Una pieza cortada en MDF |
| 9 | PI1 (proyecto integrador corto) | La página muestra la pieza y un programa |

> **Por qué así:** Python primero porque es la base de todo lo demás y de la pista avanzada. Web y láser son los "proyectos que se ven" que piden los papás y los alumnos. JS, Git, datos y 3D quedan para la ruta completa.

## 2. Áreas y módulos

### PC · Pensamiento computacional
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| PC1 | Algoritmos sin computadora: instrucciones exactas, secuencias, «robot humano» | — | OPCIONAL (gancho de PY1) | Sirve para menores de 12 o para quien nunca programó | 1 | Karel en omegaUp (OMIPS ✓) |
| PC2 | Condicionales y ciclos con bloques o Karel | PC1 | OPCIONAL | Solo si entra primaria (Fase 0, P1) | 1 | Problemas Karel de la OMIPS |

### PY · Python base
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| PY1 | Variables, tipos, `print`, `input`, operaciones | — | ENTRA | Todo empieza aquí; primer programa en 10 min | 1 | Entrada/salida estándar como en un juez |
| PY2 | Condicionales (`if`/`elif`/`else`) y lógica | PY1 | ENTRA | Decisiones: precios, niveles, reglas de juego | 1 | Casos de orilla en problemas OMI |
| PY3 | Ciclos `for` y `while`, `range` | PY2 | ENTRA | Repetir sin copiar; contar, sumar, simular | 1 | Simulación y conteo |
| **PY4** | **Funciones: `def`, parámetros, `return`** | PY3 | ENTRA · **módulo de muestra** | Ordena el código; base de las pruebas automáticas | 1 | De Python a C++, `long long`, mcd recursivo |
| PY5 | Listas: recorrer, buscar, contar, ordenar | PY4 | ENTRA | Casi todo dato real es una lista | 1 | Arreglos, búsqueda lineal vs binaria |
| PY6 | Cadenas y diccionarios | PY5 | ENTRA | Texto y conteos (palabras, inventario) | 1 | `map`/`set` de la STL |
| PY7 | Archivos y errores (`with open`, `try`) | PY6 | ENTRA | Puente a datos y automatización | 1 | Lectura rápida y formatos de entrada |

### DA · Datos y gráficas
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| DA1 | Leer un CSV y resumirlo (mínimo, máximo, promedio) | PY7 | ENTRA | Útil en cualquier carrera | 1 | Sumas prefijas |
| DA2 | Graficar con matplotlib y **exportar a SVG** | DA1 | ENTRA | Proyecto que se ve; SVG es el formato del láser y de las guías | 1 | — |
| DA3 | pandas básico | DA2 | OPCIONAL | Solo para bachillerato que lo pida | 1 | — |

### AU · Automatización
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| AU1 | Script que organiza y renombra archivos (`pathlib`) | PY7 | OPCIONAL | Muy útil, pero no se ve tanto | 1 | — |
| AU2 | Generar documentos en lote (constancias, listas de la academia) | AU1 | OPCIONAL | Caso real de Biaani | 1 | — |

### CAD · Diseño para fabricar
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| CAD1 | 2D para corte láser: formas, medidas, exportar **SVG** | — | ENTRA | Pieza real en una sesión; conecta con la marca SVG | 1 | Generar el SVG con Python |
| CAD2 | 3D: boceto, extrusión, medidas, exportar STL | CAD1 | ENTRA | Primera pieza impresa | 1 | — |
| CAD3 | CAD con código (OpenSCAD): piezas paramétricas | CAD2, PY4 | OPCIONAL | Une programación y fabricación | 1 | Geometría computacional básica |

### WEB · HTML, CSS y JavaScript
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| WEB1 | HTML: estructura, texto, imágenes, enlaces | — | ENTRA | Página propia el primer día | 1 | — |
| WEB2 | CSS: colores, tipografía, cajas, que se vea bien en el celular | WEB1 | ENTRA | Lo que hace que la página se presuma | 1 | — |
| JS1 | JavaScript: botones, eventos, cambiar la página | WEB2, PY4 | ENTRA | Interacción; mismas ideas que Python | 1 | — |
| JS2 | Animación con JS para video (HyperFrames ⚠️) | JS1 | OPCIONAL | Para los videos de divulgación de Biaani | 1 | — |

### GIT · Git y GitHub
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| GIT1 | Repositorio, commit, subir a GitHub y publicar con GitHub Pages | WEB2 | ENTRA (al final) | Su página queda en internet | 1 | Flujo de ramas |

### PI · Proyecto integrador
| ID | Tema | Prerrequisitos | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|
| PI1 | Página con mis datos + pieza diseñada y fabricada | ruta mínima | ENTRA | Cierre de la ruta mínima | 1 | — |
| PI2 | Proyecto libre con rúbrica (`plantillas/proyecto-plantilla.tex`) | ruta completa | ENTRA | Cierre de la ruta completa | 1 | Mini-juego o automatización seria |

**Ruta completa (ENTRA):** PY1–PY7 (7) + DA1–DA2 (2) + CAD1–CAD2 (2) + WEB1–WEB2 (2) + JS1 (1) + GIT1 (1) + PI1–PI2 (2) = **17 sesiones ≈ 25.5 h**. OPCIONAL: PC1–PC2, DA3, AU1–AU2, CAD3, JS2 (7 más).

## 3. Herramientas (decisión con opciones)

### Python y editor
| Opción | Costo | Pros | Contras |
|---|---|---|---|
| **A. Python 3.12 + VS Code + pytest (recomendada)** | Gratis | Lo que se usa en el trabajo real; corre pytest con un clic | Hay que instalarlo en cada máquina |
| B. Thonny | Gratis | Muy simple para principiantes | Menos útil después |
| C. Jupyter en un servidor de la academia | Gratis | Nada que instalar | Depende de la red; pytest es más incómodo |

### CAD ⚠️ (depende del sistema y del internet, Fase 0 P2)
| Opción | Costo | Corre en | Recomendación |
|---|---|---|---|
| **Inkscape (2D, SVG)** | Gratis, open source | Windows, Mac, Linux | **Sí para CAD1**: el láser lee SVG |
| **Onshape (3D)** | Plan gratuito educativo ⚠️ | Navegador | **Sí para CAD2** si hay internet estable; nada que instalar |
| FreeCAD (3D) | Gratis, open source | Windows, Mac, Linux | Alternativa sin internet; más difícil al principio |
| OpenSCAD (3D con código) | Gratis, open source | Windows, Mac, Linux | Para CAD3 (puente con programación) |
| Fusion | Licencia personal o educativa ⚠️ | Windows, Mac | No: licencia y requisitos de hardware |

### Git: ¿desde el inicio o al final?
| Opción | Pros | Contras |
|---|---|---|
| A. Desde PY1 | Hábito desde el día uno | Agrega fricción justo cuando el alumno apenas escribe su primer programa |
| **B. Módulo GIT1 al final (recomendada)** | Llega con un motivo: publicar su página | Antes se entregan carpetas o ZIP |

### Código en las guías: `listings` o `minted`
**Elegido: `listings`** (`materias/_comun/latex/biaani-codigo.sty`). `minted` colorea mejor, pero necesita Python, Pygments y `--shell-escape` en cada compilación; `listings` compila en cualquier TeX Live sin configurar nada.

## 4. Pista avanzada (concursos)

**Puerta de entrada:** PY1–PY5 dominados + un problema de selección en omegaUp. **Lenguaje:** C++ (`g++ -std=gnu++20`, como la IOI ✓).

| ID | Tema | Prerrequisitos | Ses. |
|---|---|---|---|
| AV1 | De Python a C++: tipos, `cin`/`cout`, `long long`, compilar | PY5 | 1 |
| AV2 | Complejidad: contar operaciones, ¿cabe en 1 segundo? | AV1 | 1 |
| AV3 | Arreglos, sumas prefijas y dos punteros | AV2 | 1 |
| AV4 | Ordenamiento y búsqueda binaria | AV3 | 1 |
| AV5 | Recursión y backtracking | AV4 | 1 |
| AV6 | STL: pila, cola, `set`, `map`, `priority_queue` | AV4 | 1 |
| AV7 | Algoritmos voraces | AV6 | 1 |
| AV8 | Grafos: representación, BFS y DFS | AV6 | 2 |
| AV9 | Caminos mínimos (Dijkstra) | AV8 | 1 |
| AV10 | Programación dinámica I (mochila, caminos en cuadrícula) | AV5 | 2 |
| AV11 | Matemáticas para concursos: mcd, criba de primos, aritmética modular | AV2 | 1 |
| AV12 | Simulacro de 5 h con subtareas (formato IOI ✓; formato OMI ⚠️) | todo | 1 |

**Total:** ≈ 14 sesiones. Temario basado en el syllabus de la IOI ✓; el temario propio de la OMI ⚠️ no se encontró publicado.

## 5. Diagnóstico de entrada (DX-PROG)
20 min en computadora: 6 retos con pytest, de PY1 a PY5 (y uno de PY6). El alumno empieza en el **primer módulo cuyo reto falla**. Se repite al cerrar la ruta como «antes y después».
