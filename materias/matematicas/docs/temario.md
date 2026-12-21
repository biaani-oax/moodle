# Temario de Matemáticas: 4 cursos

**Versión 0.1 · 2026-12-21 · borrador para aprobar.** Este archivo se genera desde `temario/temario.yaml` con `scripts/temario.py --md`; si algo cambia, se edita el YAML y se vuelve a generar.

Los IDs son los del mapa (`fase-1-mapa-completo.md` y `fase-1-ruta-puente.md`); no se renombran. 1 sesión = 1.5 h. **Opcional** = puede salir sin romper la ruta: el alumno lo toma según su nivel, su grado o su interés.

## Etapas de cada curso

| Etapa | Nivel | Qué cubre |
|---|---|---|
| Campamento base | básico | Recuperar huecos; lo mínimo que todo alumno del curso necesita. |
| Explorador | intermedio | Temario escolar de secundaria y bachillerato (SEP, MCCEMS, EXANI). |
| Conquistador | avanzado | Olimpiadas y concursos de matemáticas (OMMEB, OMM). |

## Resumen

| Curso | Campamento base | Explorador | Conquistador | Opcionales | Sesiones (sin opcionales) |
|---|---|---|---|---|---|
| Número y proporción | 15 | 9 | 8 | 4 | 29 |
| Álgebra y funciones | 5 | 19 | 6 | 5 | 33 |
| Geometría y trigonometría | 5 | 16 | 9 | 7 | 30 |
| Datos y azar | 1 | 9 | 9 | 4 | 17 |
| **Total** | | | | 20 de 111 temas | 109 |

Nadie recorre todo: el diagnóstico decide dónde empieza cada alumno y cada quien sigue solo su ruta.

## 1. Número y proporción

### Campamento base

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| N0 | Valor posicional y cálculo mental | — | 1 |  |  |
| N1 | Multiplicación y división de naturales | N0 | 1 |  |  |
| F1 | La fracción como medida: recta y equivalentes | N1 | 1 |  | Se agrega N1 como prerrequisito. |
| F2 | Comparar y ordenar fracciones; fracción ↔ decimal | F1 | 1 |  | Propuesta: el porcentaje pasa a P3. |
| F3 | Suma y resta de fracciones por equivalencia | F1, F2 | 1 |  |  |
| F4 | Multiplicar y dividir fracciones | F3 | 1 |  |  |
| N2 | Decimales y estimación | N1, F2 | 1 |  |  |
| N8 | Uso responsable de la calculadora | N2 | 0.5 | sí | Puede fusionarse en N2. |
| S1 | Números con signo: recta, orden y valor absoluto | F1 | 1 |  |  |
| S2 | Suma y resta con signos | S1 | 1 |  |  |
| S3 | Multiplicación y división con signos | S2 | 1 |  | La jerarquía de operaciones sale de S3 y pasa a N7. |
| N7 | Jerarquía de operaciones y paréntesis | S3 | 1 |  | Se reactiva como tema propio (antes estaba dentro de S3). |
| P1 | Razón, tasa y valor unitario | F2, N2 | 1 |  |  |
| P2 | Proporcionalidad directa y regla de tres entendida | P1, F4 | 1 |  |  |
| P3 | Porcentajes: descuentos, aumentos, ¿de cuánto era? | P2, F2, N2 | 1 |  |  |

### Explorador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| N3 | Divisibilidad: múltiplos, divisores y primos | N1 | 1 |  |  |
| N4 | MCD y MCM en problemas | N3 | 1 |  |  |
| N5 | Potencias, raíces y leyes de exponentes | N1, S3 | 1 |  | Absorbe A7 (exponentes y radicales), que estaba duplicado. |
| N6 | Notación científica | N5 | 1 |  |  |
| N10 | Reales, irracionales y radicales | N5 | 1 | sí |  |
| P4 | Proporcionalidad inversa y reparto proporcional | P2 | 1 |  | Absorbe V4 (variación inversa). |
| P5 | Escalas, mapas y planos | P2 | 1 |  |  |
| P6 | Tasas y conversión de unidades | P2, G10 (Geometría) | 1 |  | Se cruza con G10 y con física (ver pendientes). |
| P8 | Interés simple y compuesto | P3, N5 | 1 |  |  |

### Conquistador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| N9 | Sistemas de numeración: binario y bases | N5 | 1 |  | Ver pendientes: ¿matemáticas o computación? |
| P7 | Problemas de mezclas, trabajo y movimiento | P2, D3 (Álgebra), A5 (Álgebra) | 2 |  | Absorbe AP1–AP2. Ver pendientes: la parte de movimiento quizá va a física. |
| AN1 | Criterios de divisibilidad | N3 | 1 |  |  |
| AN2 | Algoritmo de la división y residuos | AN1 | 1 |  |  |
| AN3 | MCD, MCM y algoritmo de Euclides | N4, AN2 | 1 |  |  |
| AN4 | Primos y factorización canónica | N3 | 1 |  |  |
| AN5 | Congruencias | AN2 | 1 | sí |  |
| AN6 | Ecuaciones diofantinas | AN3, AN5 | 1 | sí |  |

## 2. Álgebra y funciones

### Campamento base

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| D1 | Lenguaje algebraico: traducir y evaluar | S2 (Número) | 1 |  |  |
| D2 | Ecuaciones Ax = B y Ax + B = C | D1, S3 (Número), N7 (Número), F4 (Número) | 1 |  | Se agrega N7 como prerrequisito. |
| D3 | Ax + B = Cx + D, con paréntesis y fracciones | D2, F3 (Número) | 1 |  |  |
| D4 | Despejar fórmulas | D3 | 1 |  |  |
| A1 | Términos semejantes y operaciones con expresiones | D1 | 1 |  |  |

### Explorador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| A2 | Productos notables | A1 | 1 |  |  |
| A3 | Factorización | A2 | 2 |  |  |
| A4 | Ecuaciones cuadráticas | A3 | 2 |  |  |
| A5 | Sistemas de dos ecuaciones lineales | D3 | 2 |  |  |
| A6 | Desigualdades lineales | D3 | 1 |  |  |
| A8 | Sucesiones y progresiones | D1 | 2 |  |  |
| A9 | Fracciones algebraicas | A3, F4 (Número) | 1 |  |  |
| V1 | Relaciones entre variables: tabla, gráfica y regla | P2 (Número) | 1 |  |  |
| V2 | Función lineal y = mx + b | V1, D2 | 2 |  |  |
| V3 | Función cuadrática y parábola | V2, A4 | 2 |  |  |
| V5 | Funciones exponencial y logarítmica | V2, N5 (Número) | 2 |  | Absorbe N11 (logaritmos), que estaba partido entre dos áreas. |
| V6 | Dominio, rango y composición | V2 | 1 | sí |  |
| GA1 | Plano cartesiano, distancia y punto medio | G6 (Geometría), V1 | 1 |  |  |
| GA2 | La recta: pendiente y formas de la ecuación | V2, GA1 | 2 |  |  |
| C1 | Razón de cambio (intuitivo) | V2 | 1 |  |  |
| C2 | Límites intuitivos | C1 | 1 | sí |  |
| C3 | La derivada y sus reglas | C2, N5 (Número) | 3 | sí |  |
| C4 | Aplicaciones de la derivada: optimización | C3 | 2 | sí |  |
| C5 | La integral y el teorema fundamental | C3 | 3 | sí |  |

### Conquistador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| AA1 | Suma de Gauss, sucesiones y progresiones | D1, A8 | 1 |  | Absorbe AA2 (progresiones). |
| AA3 | Productos notables y factorización (concurso) | A3 | 1 |  |  |
| AA4 | Cuadráticas, sistemas y fórmulas de Vieta | A4, A5 | 1 |  |  |
| AA5 | Polinomios y división | A3 | 1 |  | Absorbe A10. |
| AA6 | Desigualdades (incluye MA-MG) | A6 | 1 |  |  |
| AA7 | Teorema del binomio | A2, AC2 (Datos) | 1 |  | Propuesta de la revisión: darlo dentro de AC2. |

## 3. Geometría y trigonometría

### Campamento base

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| G1 | Rectas y ángulos | — | 1 |  |  |
| G2 | Triángulos: propiedades y congruencia | G1 | 2 |  |  |
| G3 | Cuadriláteros y polígonos | G2 | 1 |  |  |
| G4 | Perímetro y área de figuras planas | G3 | 2 |  |  |
| G10 | Medición y conversión de unidades | N2 (Número) | 1 |  | Estaba en dos cursos; se queda solo aquí. |

### Explorador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| G5 | Circunferencia, círculo y π | G4 | 1 |  |  |
| G6 | Teorema de Pitágoras | G2, N5 (Número) | 1 |  |  |
| G9 | Simetría y transformaciones | G3 | 1 |  | Propuesta: verlo antes de G7 (semejanza como ampliar y reducir). |
| G7 | Semejanza y teorema de Tales | G2, P2 (Número) | 2 |  |  |
| G8 | Cuerpos geométricos: área y volumen | G4, G6 | 2 |  | Se agrega G6 como prerrequisito. |
| T1 | Razones trigonométricas | G6, G7 | 2 |  |  |
| T2 | Alturas, distancias y pendientes | T1 | 1 |  |  |
| T3 | Radianes y círculo unitario | T1, G5 | 1 |  |  |
| T4 | Funciones trigonométricas y sus gráficas | T3, V2 (Álgebra) | 2 | sí |  |
| T5 | Leyes de senos y cosenos | T1 | 1 | sí | AG8 lo necesita: si sale T5, sale AG8. |
| T6 | Identidades trigonométricas | T3 | 2 | sí |  |
| GA3 | Paralelas, perpendiculares y distancia punto-recta | GA2 (Álgebra) | 1 |  |  |
| GA4 | Circunferencia (analítica) | GA1 (Álgebra), A4 (Álgebra) | 2 |  |  |
| GA5 | Parábola (analítica) | GA4, V3 (Álgebra) | 2 |  |  |
| GA6 | Elipse | GA4 | 2 | sí |  |
| GA7 | Hipérbola | GA4 | 2 | sí |  |

### Conquistador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| AG1 | Ángulos y paralelas (concurso) | G1 | 1 |  |  |
| AG2 | Congruencia y semejanza (concurso) | G2, G7 | 1 |  | Propuesta pendiente: fusionar con AG3. |
| AG3 | Pitágoras y Tales (concurso) | G6, G7 | 1 |  |  |
| AG4 | Áreas por descomposición | G4 | 1 |  |  |
| AG5 | Puntos y rectas notables | G5, G7 | 1 |  |  |
| AG6 | Ángulos inscritos | G5 | 1 |  |  |
| AG7 | Cuadriláteros cíclicos | AG5, AG6 | 1 | sí | Opcional si la meta es solo OMMEB. |
| AG8 | Leyes de senos y cosenos (concurso) | T5 | 1 | sí | Depende de T5, que es opcional. |
| AG9 | Polígonos regulares | G3 | 1 |  |  |

## 4. Datos y azar

### Campamento base

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| E1 | Recolección y representación de datos | — | 1 |  | Es el único tema de esta etapa (ver pendientes). |

### Explorador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| E2 | Media, mediana y moda | E1, N2 (Número) | 1 |  |  |
| E3 | Dispersión: rango y desviación | E2 | 1 |  |  |
| E4 | Probabilidad frecuencial y clásica | F2 (Número) | 2 |  |  |
| E5 | Técnicas de conteo | E4, N1 (Número) | 2 |  |  |
| E6 | Probabilidad condicional | E4 | 1 | sí |  |
| E7 | Muestreo, sesgos y afirmaciones engañosas | E1 | 1 |  |  |
| E8 | Relación entre dos variables y correlación | E1, V1 (Álgebra) | 1 |  |  |
| E9 | Distribución normal | E3 | 1 | sí |  |
| E10 | Inferencia y pruebas de hipótesis | E9 | 2 | sí |  |

### Conquistador

| ID | Tema | Prerrequisitos | Ses. | Opcional | Nota |
|---|---|---|---|---|---|
| AC1 | Principios de la suma y el producto | N1 (Número), E4 | 1 |  | Puerta de entrada a la combinatoria de concurso. |
| AC2 | Permutaciones y combinaciones | AC1, E5 | 1 |  |  |
| AC3 | Principio de las casillas | AC1 | 1 |  |  |
| AC4 | Inclusión-exclusión | AC2 | 1 |  |  |
| AC5 | Invarianza y paridad | N3 (Número) | 1 |  | Absorbe AR1. |
| AC6 | Grafos | AC1 | 1 |  |  |
| AC7 | Juegos y estrategias | AC5 | 1 |  |  |
| AC8 | Máximos, mínimos y casos extremos | AC1 | 1 |  | Absorbe AR2. |
| AC9 | Inducción | AA1 (Álgebra) | 1 | sí | Opcional si la meta es solo OMMEB. |

## Transversal (va dentro de los cuatro cursos)

| ID | Qué es | Cómo entra |
|---|---|---|
| DX | Diagnóstico de entrada (25 min): decide en qué tema empieza cada alumno | Propuesta: agregarle un bloque de número (N0–N2). |
| R1 | Método de cuatro pasos | Tutorial al inicio de cada curso. |
| R2 | Estrategias: dibujar, tabla, patrón, caso pequeño, hacia atrás | Tutorial en la etapa Explorador de cada curso. |
| R3 | Justificar y comunicar un argumento | En Conquistador absorbe AR3 (redacción de pruebas). |
| R4 | Modelación con datos reales | Proyecto integrador al cerrar cada curso. |
| SIM-EXANI-I | Simulacro EXANI-I (ingreso a bachillerato) | Cierre de la ruta de admisión. |
| SIM-EXANI-II | Simulacro EXANI-II (ingreso a licenciatura) | Cierre de la ruta de admisión. |
| SIM-UNIV | Simulacros SUNEO / UABJO | Opcional; falta la guía oficial de cada examen. |

## IDs fusionados (ya no son tema propio)

| ID viejo | Se da dentro de |
|---|---|
| A7 | N5 |
| N11 | V5 |
| V4 | P4 |
| A10 | AA5 |
| AA2 | AA1 |
| AR1 | AC5 |
| AR2 | AC8 |
| AR3 | R3 |
| AP1 | P7 |
| AP2 | P7 |

## Fuera de Matemáticas

Propuestos en la revisión del 2026-12-12, pero son de otra materia.

| ID | Tema | Va a | Nota |
|---|---|---|---|
| VEC1 | Vectores en el plano | `materias/fisica` | Física ya tiene MED3 (vectores: suma gráfica y componentes). |
| VEC2 | Rotar un punto con seno y coseno | `materias/fisica` | Va con MED3 o después de T3 en física. |
| IA1 | Tablas y matrices como datos | `materias/computacion-ia` |  |
| IA2 | Error y pérdida | `materias/computacion-ia` |  |
| PROG1 | Piso, techo, mod y crecimiento de funciones (concursos de programación) | `materias/computacion-ia` |  |
| PY | Micro-actividades de Python dentro de cada tema | `materias/computacion-ia` | Se quitan del temario de matemáticas. |

## Pendientes para Biaani

Nada de esto está aplicado en el temario de arriba; cada punto dice qué se dejó mientras decides.

1. **Unidades: P6, G10 y física.** G10 (medición y conversión) y P6 (tasas y conversión) se enciman, y física ya tiene MED1 (unidades y análisis dimensional). Propuesta: G10 se queda con la conversión simple, P6 se vuelve "tasas y unidades compuestas" (km/h, $/kg) y el análisis dimensional vive solo en física. Hoy quedan los dos como estaban.
2. **P7, la parte de movimiento.** Los problemas de movimiento (v = d/t, encuentros) ya los cubre MRU1 en física. Propuesta: P7 se queda con mezclas y trabajo, y el movimiento se va a física. Hoy P7 sigue completo.
3. **N9, binario y bases.** Sale en concursos de matemáticas, pero también es tema natural de Computación. Hoy está en Conquistador de Número y proporción.
4. **Datos y azar tiene un solo tema en Campamento base (E1).** Propuesta: bajar E2 (media, mediana y moda) y la parte básica de E4 (probabilidad) a Campamento. Hoy están en Explorador.
5. **Primaria.** La revisión propuso un tema N-1 (suma y resta con reagrupamiento, tablas) antes de N0. No está en el temario.
6. **Fusiones que siguen abiertas:** AG2 con AG3 (congruencia, semejanza, Pitágoras y Tales de concurso) y AA7 (binomio) dentro de AC2. Hoy son temas separados.

Ya aplicado porque venía en la propuesta de 4 cursos: la jerarquía de operaciones sale de S3 y es N7; los duplicados A7, N11, V4, A10, AA2, AR1–AR3 y AP1–AP2 se dan dentro de otro tema; G10 queda solo en Geometría.

