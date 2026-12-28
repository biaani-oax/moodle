# Armar cursos de Moodle desde archivos md

Un curso se describe con un `curso.md` y un `tema.md` por tema. El script los lee, avisa lo que falta y arma o actualiza el curso en Moodle con un solo comando. Lo que todavía no sabes se escribe como `-definir-`: el script lo reporta y sigue.

```
materias/_comun/moodle/plantillas/curso.md     machote de curso (copiar para un curso nuevo)
materias/_comun/moodle/plantillas/tema.md      machote de tema
materias/matematicas/moodle/numero/            primer curso: Matemáticas · Número y proporción
  curso.md                                     datos del curso, bienvenida y lista de temas
  temas/DX.md, F1.md … AN6.md                  un archivo por tema (28 y el diagnóstico)
tools/armar_moodle/
  armar_curso.py         revisar, plan y subir (Python 3 + PyYAML)
  generar_matematicas.py arma los md de Matemáticas desde el temario, los mapas, la cola de videos y el juego
  aplicar_plan.php       corre dentro de Moodle, en el servidor, y hace los cambios
  mdcurso.py             lectura de los md
  .env.ejemplo           datos del servidor (se copia a .env, que no se sube a git)
```

## Cómo se ve para los alumnos

Cada curso tiene una **Bienvenida** y una sección por tema.

**Bienvenida (igual en todos los cursos)**

- 🚪 **Cómo entrar y moverte:** pasos cortos para entrar y encontrar el curso.
- 🤖 **Tu asistente:** qué hace (da pistas) y qué no hace (no da respuestas). Cuando tenga dirección, se vuelve un botón.
- 📢 **Avisos:** el foro de avisos de Moodle, donde escribe el profe.
- 🗺️ **Mapa de temas:** una tabla que se arma sola con todos los temas y lo que necesitas antes de cada uno.

**Cada tema (siempre en este orden)**

Arriba, etiquetas de color con la etapa (Campamento base, Explorador o Conquistador), la familia (por ejemplo "F · Fracciones"), lo que va antes ("Antes: F1, F2", con el nombre del tema aunque sea de otro curso o de Entrenamiento) y, si aplica, "Opcional". Luego "Qué vas a aprender" y "Cómo trabajar este tema". Después, las piezas:

| # | Pieza | Qué ve el alumno | Cómo entra a Moodle |
|---|---|---|---|
| 1 | 🎬 Video del tema | El video dentro de la página, con pausa | Archivo de video subido a Moodle, o una dirección (YouTube, Nextcloud) |
| 2 | 📄 Guía para imprimir | El PDF, para imprimir o ver | Archivo PDF subido a Moodle |
| 3 | 🎮 Juego del tema · jefe: … | El juego dentro de la misma página; el nombre del jefe en el título | Por ahora una dirección mostrada dentro de la página (el demo); después, herramienta LTI 1.3 para que Moodle sepa quién juega y reciba la calificación |
| 4 | 💻 Terminal para practicar | Una ventana donde escribe comandos y ve la respuesta | Solo en materias de comandos o programación. En Matemáticas no aparece |
| 5 | 🤖 Asistente del tema | Abre el bot en otra pestaña, ya con el tema cargado | Una dirección con el tema (por ejemplo `?tema=F3`) |

- **Lo que falta no lo ven los alumnos.** Si una pieza está en `pendiente`, en su lugar queda una nota oculta "⏳ Pendiente" que solo ve el profe, con el motivo. Cuando la pieza pasa a `listo`, la nota se quita sola.
- **Notas para el profe:** cada tema tiene una etiqueta oculta con el grado SEP, por qué entra el tema y de dónde salió.
- **Avance:** cada actividad tiene "Marcar como hecha" para que el alumno vea su progreso.

**Cómo entran los alumnos:** por ahora el curso queda con **inscripción manual** (el profe inscribe a cada alumno) y **oculto** (`visible: false`) hasta que lo prendas. Si prefieres que se inscriban solos con una clave, pon `autoinscripcion: true` en `curso.md` y la clave en `.env`. `-definir-`: cómo se crean las cuentas de los alumnos (a mano, por archivo, o que se registren ellos).

## Por qué el script trabaja dentro del servidor y no con servicios web

Los servicios web de Moodle pueden crear un curso y sus secciones, pero **no pueden crear actividades con archivos** (el PDF de la guía, el video) ni páginas. Por eso:

- `armar_curso.py` (Python) corre en tu máquina: lee los md, revisa y arma un **plan**.
- `aplicar_plan.php` corre **en el servidor**, con el PHP de Moodle y su API interna, igual que `moodle-server/scripts/moodle-datos-prueba.php`. Llega por SSH.
- **No hace falta token**: no se activan servicios web ni se abre nada nuevo. El `.env` solo guarda a qué máquina entrar y dónde está Moodle.
- No usa moosh porque es una herramienta aparte que va atrasada con las versiones nuevas de Moodle; la API interna viene con Moodle.

## Reglas que cumple

- **En seco por omisión:** `subir` sin `--aplicar` solo dice qué crearía o cambiaría.
- **Idempotente:** el curso y cada actividad llevan un `idnumber` fijo (`mat-numero`, `mat-numero:F3:guia`…). Correrlo dos veces no duplica nada; la segunda vez dice "igual".
- **No borra lo tuyo:** nunca quita secciones ni actividades agregadas a mano. Solo quita sus propias notas "⏳ Pendiente". Si sobran secciones al final, solo avisa.
- **No toca el contenido de las guías:** lee el PDF compilado tal cual.

## Comandos

Todos desde la raíz del repo `moodle`. Necesita Python 3 y PyYAML (`python3-yaml` en Ubuntu, ya suele venir).

**1. En tu máquina, en secuencia** (cada uno espera al anterior):

```bash
python3 tools/armar_moodle/armar_curso.py revisar materias/matematicas/moodle/numero/curso.md
python3 tools/armar_moodle/armar_curso.py plan    materias/matematicas/moodle/numero/curso.md
cp tools/armar_moodle/.env.ejemplo tools/armar_moodle/.env
nano tools/armar_moodle/.env        # MOODLE_SSH y MOODLE_DIR
```

**2. Prueba en seco contra el Moodle real** (no cambia nada; pide tu contraseña de sudo en el servidor):

```bash
python3 tools/armar_moodle/armar_curso.py subir materias/matematicas/moodle/numero/curso.md
```

Si prefieres ver los comandos antes de que corran:

```bash
python3 tools/armar_moodle/armar_curso.py subir materias/matematicas/moodle/numero/curso.md --solo-comandos
```

**3. Subirlo de verdad** (solo cuando digas que sí):

```bash
python3 tools/armar_moodle/armar_curso.py subir materias/matematicas/moodle/numero/curso.md --aplicar
```

**Cuando una pieza esté lista:** en su tema.md cambia `estado: pendiente` por `estado: listo`, pon el `archivo:` o la `url:` y vuelve a correr el paso 3. Solo cambia esa pieza.

**Volver a generar los md de Matemáticas.** El temario de 4 cursos todavía vive en una rama sin unir, por eso el primer comando lo saca de ahí. Cuando lo unas a main, quita `--temario`.

**Comando** (por ejemplo, cuando haya videos listos en la cola). Solo crea los que faltan; con `--forzar` reescribe todos y pierdes lo que editaste a mano:

```bash
git show origin/claude/project-thread-97yjgo:materias/matematicas/temario/temario.yaml > /tmp/temario.yaml
python3 tools/armar_moodle/generar_matematicas.py --temario /tmp/temario.yaml --cola ~/git/drafts/hyperframes/cola.md --juego ~/git/biaani-game
```

**Probar en un Moodle de prueba en tu misma máquina:**

```bash
python3 tools/armar_moodle/armar_curso.py subir materias/matematicas/moodle/numero/curso.md --moodle-local /ruta/a/moodle --aplicar
```

## Lo que se probó

En la nube, con un **Moodle 5.3.2+** de prueba (la misma versión que bln50; PostgreSQL 17, PHP 8.3) y antes con un Moodle 5.2.6:

- Número y proporción en 5.3: creó el curso (147 actividades, 30 secciones); la segunda corrida no cambió nada. Al pasar piezas a `listo`, cambiar el orden de dos temas y ocultar uno, solo cambió eso, sin avisos de Moodle, y la vista de alumna no muestra notas de pendiente ni la sección oculta.
- En bln50, la prueba en seco (26 de diciembre) dio 180 por crear y ningún error.

Pruebas anteriores, en 5.2.6:

- Con **Número y proporción**: creó la categoría, el curso, las 30 secciones (bienvenida, diagnóstico y 28 temas), el mapa y las notas ocultas; una segunda corrida no cambió nada (181 iguales).
- Antes lo probé igual con el curso de la ruta puente (17 secciones), que el generador también sabe armar con `--curso puente`.
- Al pasar F3 a `listo` con un PDF, un video y dos direcciones, creó las 4 actividades, quitó las 4 notas de pendiente y dejó el orden video, guía, juego, asistente.
- Al cambiar el título del tema, el PDF y la dirección del juego, actualizó solo eso, y la corrida siguiente ya no cambió nada.
- Como alumna de prueba, la página del curso muestra las secciones y no muestra ninguna nota de pendiente.

- La imagen del curso y la autoinscripción con clave (tomada del `.env`) también se probaron.

**Sin probar:** el juego como herramienta LTI (`tipo: lti`) y la subida con `--aplicar` a bln50. En bln50 el sudo pide contraseña, así que la prueba en seco se corrió por Ansible.

## Pendientes `-definir-`

- Dónde vive Moodle en bln50 (`MOODLE_DIR`, se supone `/var/www/moodle`) y con qué usuario entras por SSH.
- Fecha de inicio del curso, imagen de la tarjeta y si el curso se llama así.
- Cómo se crean las cuentas de los alumnos.
- Dónde se publican los videos (subidos a Moodle o en otra dirección) y la dirección del juego y del asistente.
