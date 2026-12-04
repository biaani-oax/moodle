# Investigación: metodologías y evidencia para las dos pistas (Base y Avanzado)

**Fecha:** 2026-12-04 · **Estado:** borrador de Claude. Las decisiones de la sección 3 están **tomadas por mí para que tengas una base**; todas se pueden revertir.

**Convención:** ✓ = lo vi en una fuente (con enlace al final). ⚠️ = supuesto mío o no verificado.

---

## 1. Qué encontré y qué cambia en el diseño

### 1.1 La frecuencia de las sesiones pesa más que su duración
- El meta-análisis de tutoría de Nickow, Oreopoulos y Quan (experimentos aleatorizados) da un efecto promedio de **0.37 desviaciones estándar** en la versión de 2020 y **0.288** en la de 2024. Los efectos son mayores con docentes o paraprofesionales como tutores, en grados menores, con **al menos 3 días por semana** y durante el horario escolar, más que después de clases. ✓ [1][2]
- La Education Endowment Foundation (EEF) dice que la tutoría en grupo pequeño (2 a 5 alumnos) da en promedio **4 meses extra de progreso al año** (**3 meses** en los estudios de matemáticas). Funciona mejor si se dirige a las necesidades específicas del alumno con evaluación diagnóstica, y las sesiones frecuentes, **unas 3 veces por semana, de hasta una hora, durante unas 10 semanas**, muestran el mayor impacto. ✓ [3]
- **Lo que esto implica para Biaani:** una sesión semanal de 1.5 h con 6 alumnos queda fuera del rango con más evidencia (grupo de 5 o menos y 3 o más sesiones por semana). No invalida el modelo, pero conviene compensar. Ver D3 y D4.

### 1.2 La calidad de la implementación decide
- En Nashville se intentó escalar tutoría de alta dosificación (125 000 horas con educadores capacitados) y los resultados fueron mínimos: casi nada en lectura y **ningún efecto detectable en matemáticas**. ✓ [4] Una sesión de tutoría "porque sí" no basta: el material tiene que estar alineado y bien diseñado.

### 1.3 Aprendizaje para el dominio (mastery)
- En la definición de la EEF, los resultados que se esperan son fijos y lo que varía es el tiempo que cada alumno necesita; a quien no lo logra se le da apoyo extra y se repite el ciclo de estudiar y evaluar hasta alcanzar el criterio. ✓ [5] Eso es lo que ya definimos: 1 módulo por sesión y repaso si no lo domina.
- La EEF también advierte que detrás del promedio hay **mucha variación** entre enfoques de dominio. ✓ [5] Por eso se prueba con alumnos reales antes de escalar (Fase 3).

### 1.4 Espaciado, recuperación, intercalado y ejemplos resueltos
- La guía de práctica del IES (EE. UU.) recomienda espaciar el aprendizaje, **alternar ejemplos resueltos con ejercicios** y usar cuestionarios con recuperación activa. ✓ [6][7]
- Una revisión posterior advierte que espaciado, intercalado y recuperación **no siempre garantizan más aprendizaje**; hay que decidir según el proceso cognitivo que se busca. ✓ [8] Por eso en el prompt original dice "úsalo con criterio".

### 1.5 Pista Avanzada: cómo es el concurso en México
- **OMMEB** (Olimpiada Mexicana de Matemáticas para Educación Básica): Nivel I = 4.º y 5.º de primaria; Nivel II = 6.º de primaria y 1.º de secundaria; Nivel III = 2.º de secundaria. ✓ [9]
- **Temario OMMEB** (cuatro áreas) ✓ [10]:
  - Combinatoria: suma y producto, permutaciones, combinaciones, inclusión-exclusión, inducción, principio de las casillas, grafos, teoría de juegos, invarianza, principios del máximo y del mínimo.
  - Geometría: áreas, Pitágoras, Tales, semejanza y congruencia, puntos notables, leyes de senos y cosenos, circunferencia y cuadriláteros cíclicos.
  - Teoría de números: divisibilidad, algoritmo de la división, residuos, mcd y mcm, primos, factorización canónica, congruencias, ecuaciones diofantinas.
  - Álgebra: suma de Gauss, sucesiones y progresiones, ecuaciones lineales y cuadráticas, sistemas, productos notables, factorización, polinomios, desigualdades básicas, binomio.
- **Formato** ✓ [10]: Nivel I, 15 problemas en 90 min, solo respuesta final. Niveles II y III, 15 problemas en 120 min: 12 de respuesta final y 3 de redacción con puntos parciales. Además hay una **prueba por equipos** de 8 problemas en 70 min, con discusión oral en los primeros 10 min.
- **Olimpiada de Física (SMF)**: los exámenes estatales y nacionales piden resolver problemas con varios incisos y tienen parte teórica y parte experimental ✓ [11][12]. Hay también un Concurso Nacional de Talentos en Física de nivel secundaria ✓ [13].
- **Olimpiada de Informática (OMI)**: la 30.ª edición fue en 2025 en Guadalajara ✓ [14]; los selectivos que encontré usan **C++** ✓ [15]. ⚠️ Si el curso usa Python, la pista de informática tendrá que migrar o verificar qué lenguajes se aceptan.
- **Los círculos matemáticos rusos** (Fomin, Genkin, Itenberg): secuencias de problemas donde casi cualquier alumno puede resolver los primeros, pero los mismos principios llevan a problemas muy difíciles ✓ [16]. Los capítulos arrancan con paridad y combinatoria ✓ [17]. Un manual de círculos matemáticos recomienda que el docente hable poco y que sean los alumnos quienes hablen más ✓ [18].
- **Lo que esto implica:** la pista Avanzada es **resolución de problemas con discusión**, no clase magistral. Los exámenes de Avanzado deben imitar el formato OMMEB (parte A de respuesta final, parte B de redacción, y una prueba por equipos que además es un buen juego).

### 1.6 Pista Base: referencias oficiales
- **SEP, Fase 6 (secundaria):** los contenidos de matemáticas listados en el panorama incluyen fracciones y decimales, positivos y negativos, operaciones y relaciones inversas, regularidades, introducción al álgebra, ecuaciones lineales y cuadráticas, funciones, rectas y ángulos, figuras y cuerpos, circunferencia, medición, datos, tendencia central y dispersión, y azar y probabilidad ✓ [19]. Los grados exactos de la tabla venían aplanados: ⚠️ confirmar en el PDF.
- **SEP, Fase 5 (primaria):** cuadernos de "Desarrollo de habilidades" con números, multiplicación y división como operaciones inversas, proporcionalidad, cuerpos y figuras, medición y datos ✓ [20][21]. Sirven para ubicar el **origen** de los huecos de los alumnos de secundaria.
- **MCCEMS (bachillerato), progresiones de aprendizaje** ✓ [22]:
  - **Pensamiento Matemático I:** pensamiento estadístico y probabilístico (15 progresiones: azar, conteo, probabilidad, datos, correlación, muestreo, distribución normal, inferencia).
  - **Pensamiento Matemático II:** pensamiento aritmético, algebraico y geométrico (divisibilidad, mcd, lenguaje algebraico…; solo vi las primeras cinco).
  - **Pensamiento Matemático III:** pensamiento variacional (solo el título).
  - ⚠️ **Corrección a la Fase 1:** en la tabla de la ruta puente escribí que PM I era "aritmético" y PM II "algebraico y geométrico", tomado de un documento marco anterior. El documento de progresiones que revisé hoy pone **PM I = estadístico y probabilístico**. Verifica con tu plantel qué versión se usa.
  - ⚠️ **Temas Selectos:** los programas que encontré no coinciden en semestre y contenido (uno ubica TSM II en sexto semestre con cálculo; otro, geometría analítica). No los usé como verdad.
- **Evaluación diagnóstica SEP–Mejoredu:** hay instrumentos de lectura y matemáticas basados en "aprendizajes fundamentales", de 2.º de primaria a 3.º de secundaria ✓ [23]. Sirven de **inspiración** para tu diagnóstico de entrada. ⚠️ Una fuente la menciona como "extinta", verifica si los instrumentos siguen disponibles.
- **Exámenes de admisión (Ceneval)** ✓: EXANI-I (bachillerato) tiene 130 reactivos, 40 de pensamiento matemático [24]. EXANI-II (licenciatura) dura unas 3 h, con 30 reactivos de pensamiento matemático [25][26]. Su temario incluye inecuaciones, ecuaciones cuadráticas, trigonometría y estadística [27]. El Sistema de Universidades Estatales de Oaxaca (SUNEO) publica guías de ingreso con temario de matemáticas [28]. ⚠️ No revisé el examen de la UABJO.

---

## 2. Lo que NO investigué o no pude verificar
- Grados SEP de **geometría, estadística, probabilidad y física** en Fase 6: la consulta al PDF no fue aprobada; todo eso va con ⚠️ en el mapa.
- **Programa de física** de secundaria y bachillerato (lo cubre el prompt de física).
- Singapur (CPA), Hungría, AoPS/Beast Academy, Khan Academy: los menciono por lo que ya sé, **sin fuente nueva**.
- **Licencias:** si se pueden reproducir problemas de OMM/OMMEB en tus guías. Mientras tanto, escribe problemas "al estilo de" y cita la fuente.
- Si hay **comité estatal de OMM/OMMEB en Oaxaca** y su calendario.

---

## 3. Decisiones que tomé (revisables)

| # | Decisión | Por qué | Costo |
|---|---|---|---|
| D1 | **Dos pistas por tema:** `base` (regularización, estándares SEP y Ceneval) y `avanzado` (concursos). Misma estructura de carpetas en guías, ejercicios y exámenes. | Pediste ambas y la Base es el ingreso fijo. | Duplica carpetas, no el trabajo: Avanzado solo se escribe donde hay alumnos. |
| D2 | **Base:** ejercicios con el estilo y la estandarización SEP/Ceneval (opción múltiple en simulacros). Metodología: dominio + recuperación + ejemplos con desvanecimiento. **Avanzado:** sesiones de resolución de problemas con discusión; exámenes en formato OMMEB (parte A, parte B y prueba por equipos). | Cada pista se parece a su prueba final. | Dos estilos de examen. |
| D3 | **Compensar la frecuencia semanal baja** con práctica corta espaciada en Moodle (3 cuestionarios de 5 a 10 min entre sábados). ⚠️ **Es una hipótesis mía**, no está probada como equivalente a las sesiones presenciales. | La evidencia favorece 3 o más contactos por semana. | Preparar el banco de reactivos; encaja con el servidor Moodle. |
| D4 | **Grupo objetivo de 5 alumnos** (tope de 6, como dijiste). | La EEF: cuanto más pequeño, mejor. | Hay que pagarlo con tarifa o ajustar la lista de espera. |
| D5 | **Puerta de entrada a Avanzado:** módulos F1–F4, S1–S3 y D1–D2 dominados (o equivalentes) más 1 problema de selección con discusión. | Los problemas de concurso suponen cálculo sin errores de signo ni de fracciones. | 1 sesión de selección por alumno. |
| D6 | **Meta realista de Avanzado:** piloto de 4 a 6 alumnos hacia una etapa estatal de OMMEB u OMM. **Todo lo demás es adicional.** | Evita el trabajo infinito. | Falta confirmar si hay comité en Oaxaca. |
| D7 | **Informática y concursos de programación** quedan para el prompt de programación y se deciden allí (Python vs C++). | Cada materia decide su pista avanzada. | — |

## Fuentes
1. Nickow, Oreopoulos y Quan, NBER WP 27476 (2020): https://www.nber.org/papers/w27476
2. Nickow et al., "The Promise of Tutoring for PreK–12 Learning", versión 2024: https://nssa.stanford.edu/studies/promise-tutoring-prek-12-learning-systematic-review-and-metaanalysis-experimental-evidence
3. EEF, Small group tuition: https://educationendowmentfoundation.org.uk/evidence-summaries/teaching-learning-toolkit/small-group-tuition
4. ASCD, "A Closer Look at High-Dosage Tutoring" (cita a Kraft et al., 2024): https://www.ascd.org/el/articles/a-closer-look-at-high-dosage-tutoring
5. EEF, Mastery learning: https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/mastery-learning
6. IES, Organizing Instruction and Study to Improve Student Learning (2007): https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf
7. IES, resumen de recomendaciones: https://ies.ed.gov/ncee/WWC/PracticeGuide/1/Published
8. "One Size Does Not Fit All" (espaciado, intercalado y recuperación): https://pmc.ncbi.nlm.nih.gov/articles/PMC10950551
9. OMMEB, convocatoria 2021: https://www.ommenlinea.org/wp-content/convocatorias2021/Convocatoria_OMMEB.pdf
10. OMMEB, convocatoria 2022 (temario y formato): https://www.ommenlinea.org/wp-content/docs2022/ommeb_22.pdf
11. Olimpiada de Física, convocatoria estatal Puebla: https://www.fcfm.buap.mx/olimfis/olimfispue-estatal/Documentos/convocatoria-estatal.pdf
12. Olimpiada de Física, Veracruz 2023: https://www.uv.mx/ffia/files/2012/09/O-2023-convoca-v2.pdf
13. Concurso Nacional de Talentos en Física, secundaria 2023: https://www.tochtli.fisica.uson.mx/olimpiadaz/secundarias/conv2023.pdf
14. Comunicado OMI 2025 (Cimat): https://www.cimat.mx/wp-content/uploads/2025/10/Comunicado-Guanajuato-obtiene-2-medallas-de-oro-y-6-de-plata-en-la-Olimpiada-Mexicana-de-Informática-OMI-2025.pdf
15. Selectivo OIEG (C++): https://www.cimat.mx/~amor/Omi/Entrenamiento/Entrenamiento_VI/Selectivo_3_OIEG_VI.pdf
16. Fomin, Genkin, Itenberg, Mathematical Circles (prefacio): https://www.scribd.com/doc/48912461/Mathematical-Circles
17. Mathematical Circles, contenido: https://www.cut-the-knot.org/books/circles/content.shtml
18. Guía de círculos matemáticos (arXiv): https://arxiv.org/pdf/1512.06278
19. SEP, Programa Sintético Fase 6: https://educacionbasica.sep.gob.mx/wp-content/uploads/2024/08/7.pdf
20. SEP, Desarrollo de habilidades Matemáticas Fase 5, parte 1: https://educacionbasica.sep.gob.mx/wp-content/uploads/2024/10/Desarrollo-de-habilidades-Matematicas-Fase-5-Parte-1.pdf
21. SEP, Desarrollo de habilidades Matemáticas Fase 5, parte 2: https://educacionbasica.sep.gob.mx/wp-content/uploads/2025/DGDC/CUADERNOS_WEB_20251124/WEB%20Mate%20Fase%205.2.pdf
22. SEP, Progresiones de aprendizaje de Pensamiento Matemático: https://educacionmediasuperior.sep.gob.mx/work/models/sems/Resource/13634/1/images/Progresiones%20de%20aprendizaje%20-%20Pensamiento%20matematico(1).pdf
23. SEP–Mejoredu, Evaluación diagnóstica: https://educrea.cl/wp-content/uploads/2023/03/Evaluacion_Diagnostica_AED_compressed.pdf
24. Ceneval, Guía EXANI-I 2024: https://www.uv.mx/escolar/licenciatura2024/guias/EXANI-I_Guia-para-el-sustentante.pdf
25. Ceneval, Guía EXANI-II: https://www.uv.mx/escolar/licenciatura2024/guias/EXANI-II_Guia-para-el-sustentante.pdf
26. Ceneval, EXANI-II 2023 (estructura): https://ingreso.uady.mx/licenciatura/docs/2_EXANI_II_guia_sustente_2023.pdf
27. Ceneval, temario de áreas transversales EXANI-II: https://ingreso.uady.mx/licenciatura/docs/Temario-de-las-areas-transversales-EXANI-II-1.pdf
28. SUNEO, guía de ingreso: https://unca.edu.mx/servicios_escolares/guias/2023/GUIA INFORMÁTICA SUNEO.pdf
