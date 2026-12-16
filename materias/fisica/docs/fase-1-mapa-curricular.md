# Fase 1: mapa curricular de Física y ruta puente. Borrador para aprobar

**Curso de Física Biaani** · versión 0.1 · 2026-12-04 · generado al correr `prompts/prompt-fisica.md`

**Cómo leer las tablas**
- **Módulo:** 1 módulo = 1 sesión de 1.5 h. Si el alumno no lo domina, la siguiente sesión es repaso; el módulo no crece.
- **Grado SEP:** ✓ = el título del contenido aparece en la fuente; ⚠️ = grado o detalle por verificar con el documento en la mano. Las fuentes están en [`investigacion-fuentes.md`](investigacion-fuentes.md).
- **Estado:** ENTRA (ruta mínima), OPCIONAL (solo si el grado o semestre del alumno lo pide) o SALE.
- **Pista avanzada:** qué se trabaja del tema para la Olimpiada de Física (temario verificado ✓ en la convocatoria estatal de la SMF en Veracruz: mecánica, cuerpo rígido, hidromecánica, termodinámica, oscilaciones y ondas, campo eléctrico, corriente y campo magnético, ondas electromagnéticas).

Hallazgos que cambian el plan:
1. En la **secundaria (Fase 6)** la física se concentra en **2.º grado** ✓ (el panorama del Programa Sintético pone Biología en 1.º, Física en 2.º y Química en 3.º). Los títulos de contenido sí se ven ✓; la asignación exacta por grado de algunos (electromagnetismo, Universo) quedó ⚠️ porque la tabla viene aplanada en el PDF.
2. En el **bachillerato (MCCEMS)** ya no hay "Física I y II" en el tronco común: la física vive dentro de los conceptos centrales de Ciencias Naturales, sobre todo **"Conservación de la energía y sus interacciones con la materia"** ✓ y **"La materia y sus interacciones"** ✓. Los semestres salieron de un documento de trabajo marcado "no citar" ⚠️. Muchos subsistemas (DGB, DGETI, CCH, preparatorias estatales) siguen dando Física con su propio programa ⚠️: **conviene preguntar a cada alumno qué programa lleva** (Fase 0).
3. La **etapa estatal de la olimpiada es solo examen teórico** (hasta 3 h en 2022; 3.5 h en 2026) ✓; el experimental aparece en la etapa nacional ✓. Por eso la pista avanzada practica análisis de datos en papel desde el principio.

---

## 0. Ruta puente (lo previo que más se falla)

No se repite: se manda al módulo de matemáticas que ya existe.

| Hueco | Síntoma en física | Módulo de Matemáticas |
|---|---|---|
| Aritmética con unidades y conversiones | "Me dio 36" (¿36 qué?) | G10 |
| Notación científica y potencias de 10 | No puede con \(1.5\times10^8\) km | N5–N6 |
| Proporcionalidad | No ve que doble tiempo = doble distancia | P1–P3 |
| Despeje de fórmulas | Sabe \(v=d/t\) pero no saca \(t\) | D1–D4 |
| Lectura de gráficas y pendiente | No lee la rapidez en una gráfica x–t | V1–V2 |
| Fracciones y signos | Errores en \(\Delta x\) negativos | F1–F4, S1–S3 |

El **diagnóstico de entrada** de matemáticas (DX, 25 min) se reutiliza agregando 4 reactivos de física (unidades, \(v=d/t\), gráfica x–t, despeje) ⚠️ por escribir.

---

## 1. Medición y unidades (MED)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| MED1 | Magnitudes, Sistema Internacional y conversiones | Sec. 2.º ✓ ("Unidades y medidas utilizados en Física") | G10 | ENTRA | Sin unidades no hay respuesta correcta. | 1 | Análisis dimensional (adivinar fórmulas por unidades) |
| MED2 | Notación científica, cifras significativas e incertidumbre | Sec. 2.º ⚠️ / Bach. ⚠️ | N5, MED1 | ENTRA | Base de toda práctica experimental. | 1 | Propagación de incertidumbre; mínimos cuadrados |
| MED3 | Vectores: suma gráfica y componentes | Bach. ⚠️ | MED1, T1 | ENTRA | Se necesita para fuerzas y tiro parabólico. | 1 | Descomposición en planos inclinados |

## 2. Movimiento (MRU, MUA, TP, MCU)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| **MRU1** | Rapidez constante: \(v=d/t\) con unidades | Sec. 2.º ✓ ("Interacciones en fenómenos relacionados con la fuerza y el movimiento") | MED1, D1 | ENTRA | Primer modelo físico; **módulo de muestra (Fase 3)**. | 1 | Encuentros, rapidez media, datos con incertidumbre (hecho) |
| MRU2 | Gráficas x–t y v–t; rapidez media e instantánea | Sec. 2.º ⚠️ / Bach. ⚠️ | MRU1, V1 | ENTRA | Leer gráficas es lo que más pregunta el EXANI ⚠️. | 1 | Área bajo v–t; gráficas por tramos |
| MUA1 | Aceleración constante (MRUA) | Bach. ⚠️ | MRU2, D3 | ENTRA | Tema central de mecánica. | 2 | Problemas de persecución con aceleración |
| MUA2 | Caída libre y tiro vertical | Bach. ⚠️ | MUA1 | ENTRA | Aplicación directa de MUA1. | 1 | Tiempo de reacción con regla que cae (experimental) |
| TP1 | Tiro parabólico | Bach. ⚠️ | MUA2, MED3 | OPCIONAL | Solo si el semestre lo pide. | 2 | Alcance máximo, tiro desde altura |
| MCU1 | Movimiento circular uniforme | Bach. ⚠️ | MRU1 | OPCIONAL | — | 1 | Aceleración centrípeta, peraltes |

## 3. Fuerzas (DIN)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| DIN1 | Fuerza, peso y diagrama de cuerpo libre | Sec. 2.º ✓ (fuerza y movimiento) | MED3 | ENTRA | El DCL es la herramienta de todo el bloque. | 1 | DCL de sistemas con poleas |
| DIN2 | Leyes de Newton | Sec. 2.º ⚠️ / Bach. ⚠️ | DIN1, MUA1 | ENTRA | — | 2 | Sistemas de varios cuerpos |
| DIN3 | Fricción y plano inclinado | Bach. ⚠️ | DIN2 | ENTRA | Contexto maker: rampas de MDF. | 1 | Coeficiente de fricción medido (experimental) |
| DIN4 | Equilibrio y torca | Bach. ⚠️ | DIN1 | OPCIONAL | — | 1 | **Cuerpo rígido** ✓ (temario olimpiada) |

## 4. Trabajo, energía y potencia (ENE) · Momento (MOM) · Gravitación (GRA)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| ENE1 | Energía cinética y potencial | Sec. 2.º ⚠️; MCCEMS "Conservación de la energía…" ✓ | MED1 | ENTRA | Es el corazón del MCCEMS. | 1 | — |
| ENE2 | Trabajo y potencia | Bach. ⚠️ | ENE1, DIN2 | ENTRA | — | 1 | Potencia de un motor maker |
| ENE3 | Conservación de la energía mecánica | MCCEMS ✓ (concepto central) | ENE1 | ENTRA | — | 1 | Energía con fricción; montañas rusas |
| MOM1 | Momento lineal y choques | MCCEMS ⚠️ (colisiones) | DIN2 | OPCIONAL | — | 1 | Choques elásticos e inelásticos |
| GRA1 | Gravitación y Sistema Solar | Sec. ✓ ("Composición del Universo y Sistema Solar"; grado ⚠️) | DIN2 | OPCIONAL | — | 1 | Órbitas circulares, tercera ley de Kepler |

## 5. Fluidos (FLU)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| FLU1 | Densidad y presión | Sec. ✓ (materia); MCCEMS ✓ (masa, densidad) | MED1 | ENTRA | — | 1 | **Hidromecánica** ✓ |
| FLU2 | Principios de Pascal y Arquímedes | Sec. 2.º ✓ ("Principios de Pascal y de Arquímedes") | FLU1 | ENTRA | Barcos de impresión 3D. | 1 | Flotación con varios fluidos |

## 6. Calor y temperatura (CAL)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| CAL1 | Temperatura, escalas y dilatación | Sec. ⚠️; MCCEMS ✓ (temperatura) | MED1 | ENTRA | — | 1 | — |
| CAL2 | Calor, calor específico y equilibrio térmico | MCCEMS ✓ (equilibrio térmico) | CAL1 | ENTRA | — | 1 | **Termodinámica** ✓: calorimetría |
| CAL3 | Conducción, convección y radiación | MCCEMS ✓ | CAL2 | OPCIONAL | — | 1 | — |

## 7. Ondas, sonido y luz (OND)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| OND1 | Ondas mecánicas: \(v=\lambda f\) | Bach. ⚠️ | MRU1 | ENTRA | — | 1 | **Oscilaciones y ondas** ✓: péndulo y resorte (MAS) |
| OND2 | Sonido | Bach. ⚠️ | OND1 | ENTRA | Contexto: música y streaming. | 1 | Efecto Doppler (cualitativo) |
| OND3 | Luz: reflexión y refracción | Bach. ⚠️ | OND1 | OPCIONAL | — | 1 | Lentes delgadas |
| OND4 | Espectro electromagnético | MCCEMS ✓ (radiación y longitud de onda) | OND1 | OPCIONAL | — | 1 | **Ondas electromagnéticas** ✓ |

## 8. Electricidad y magnetismo (ELE)

| ID | Tema | Grado SEP | Prerreq. | Estado | Razón | Ses. | Pista avanzada |
|---|---|---|---|---|---|---|---|
| ELE1 | Carga y ley de Coulomb | Bach. ⚠️ | MED2 | OPCIONAL | — | 1 | **Carga y campo eléctrico** ✓ |
| ELE2 | Corriente, voltaje y ley de Ohm | Sec. ✓ ("Interacciones de la electricidad y el magnetismo"; grado ⚠️) | MED1, P2 | ENTRA | Se arma en el maker space. | 1 | Resistencia interna de una pila |
| ELE3 | Circuitos en serie y en paralelo | Bach. ⚠️ | ELE2 | ENTRA | Proyecto con LEDs. | 1 | Leyes de Kirchhoff |
| ELE4 | Potencia eléctrica y consumo (recibo de luz) | Bach. ⚠️ | ELE2, ENE2 | ENTRA | Muy concreto para las familias. | 1 | — |
| MAG1 | Magnetismo e inducción | Sec. ✓ (mismo contenido; grado ⚠️) | ELE2 | OPCIONAL | — | 1 | **Corriente y campo magnético** ✓ |

---

## 9. Pista avanzada (concursos)

| Elemento | Propuesta |
|---|---|
| Referencia | Olimpiada de Física de la SMF, etapa estatal (convocatoria de Veracruz como modelo: 8 áreas de temario ✓, nacidos después del 30 de junio de 2007 para 2026 ✓). ⚠️ Revisar la convocatoria de **Oaxaca** cuando salga. |
| Formato de examen | Plantilla `plantillas/examen-olimpiada-plantilla.tex`: Parte I teórica (problemas de varios incisos y una estimación de Fermi) + Parte II de análisis de datos. 3 h. |
| Por módulo | Una página `avanzado/<ID>-avanzado.tex` con 2–3 problemas de varios incisos, una estimación y un problema de datos con incertidumbre. |
| Experimental | Desde MED2: incertidumbre y ajuste de rectas. Prácticas con equipo maker en MRU1, MUA2, DIN3, FLU2, ELE2. |
| Concursos de secundaria | ⚠️ No verifiqué uno nacional de física para secundaria; por ahora la pista avanzada apunta a bachillerato. |

---

## 10. Ruta mínima (ENTRA)

MED1–MED3 (3) · MRU1, MRU2, MUA1 (2), MUA2 (5) · DIN1, DIN2 (2), DIN3 (4) · ENE1–ENE3 (3) · FLU1–FLU2 (2) · CAL1–CAL2 (2) · OND1–OND2 (2) · ELE2–ELE4 (3)

**22 módulos, 24 sesiones** (unos 6 meses a una sesión por semana). Los OPCIONALES suman 11 sesiones más.

**Puerta:** aprobación de Edgardo.
