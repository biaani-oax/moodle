---
# ─────────────────────────────────────────────────────────────────────────────
# MACHOTE DE TEMA. Un archivo por tema: <carpeta del curso>/temas/<ID>.md
# Cada tema es una sección de Moodle con sus piezas SIEMPRE en este orden:
#   1 video · 2 guía para imprimir · 3 juego con su jefe · 4 terminal · 5 asistente
# estado de cada pieza:
#   listo      se publica para los alumnos
#   pendiente  no se publica; queda una nota oculta que solo ve el profe
#   no-aplica  no aparece (por ejemplo, terminal en Matemáticas)
# ─────────────────────────────────────────────────────────────────────────────
tipo: tema
id: T1                         # igual que el nombre del archivo y que el ID del mapa de la materia
titulo: "Nombre del tema"      # la sección se llama "T1 · Nombre del tema"
familia: "Familia o bloque"    # etiqueta de color en la sección
etapa: campamento              # entrenamiento · campamento · explorador · conquistador
prerrequisitos: []             # IDs de temas que van antes
sesiones: 1                    # sesiones de 1.5 h
opcional: false                # true = aparece con la etiqueta "Opcional"
visible: true                  # false = sección oculta para los alumnos

piezas:
  video:
    estado: pendiente
    archivo: -definir-         # MP4 o WebM: se sube a Moodle y se ve dentro de la página
    # url: https://...         # o una dirección (YouTube, Nextcloud) en lugar de archivo
    # nombre: "Video: ..."     # opcional; si no, "Video del tema"
    # texto: "..."             # opcional; si no, el texto de siempre
  guia:
    estado: pendiente
    archivo: -definir-         # PDF compilado (ruta desde la raíz del repo)
  juego:
    estado: pendiente
    tipo: url                  # url = el juego dentro de la página (demo) · lti = herramienta LTI 1.3
    url: -definir-
    jefe: -definir-            # nombre del jefe del tema; aparece en el título de la actividad
    # lti_tipo: 3              # solo con tipo: lti; número de la herramienta registrada en Moodle
  terminal:
    estado: no-aplica          # solo en materias de comandos o programación
    url: -definir-
  asistente:
    estado: pendiente
    url: -definir-             # el bot del juego con este tema ya cargado
    # mostrar: nueva           # nueva = abre en otra pestaña · incrustar = dentro de la página

# extras:                      # opcional: actividades que van después del asistente
#   - clave: practica
#     nombre: "🧩 Práctica interactiva"
#     archivo: ruta/a/pagina.html
#     texto: "..."
---

## Qué vas a aprender
Una o dos frases en palabras del alumno. Sin código ni palabras en inglés.

## Cómo trabajar este tema
1. Mira el video.
2. Resuelve la guía con lápiz.
3. Escribe tus resultados en el juego y enfrenta al jefe.
4. Si te atoras, pregúntale al asistente.

## Notas para el profe
Esto queda en una etiqueta oculta: solo la ve el profe. Material de clase, grado SEP, lo que falta.
