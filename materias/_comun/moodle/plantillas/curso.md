---
# ─────────────────────────────────────────────────────────────────────────────
# MACHOTE DE CURSO. Copia este archivo como materias/<materia>/moodle/<curso>/curso.md
# Lo que no sepas todavía, déjalo en «-definir-»: el script lo reporta y sigue.
# Todo lo que está aquí arriba son datos; el texto para los alumnos va abajo, en bloques "## ".
# ─────────────────────────────────────────────────────────────────────────────
tipo: curso

# Clave única del curso. El script la usa para encontrarlo en Moodle: NO la cambies después de subirlo.
idnumber: materia-curso

nombre: "Materia · Nombre del curso"      # el nombre largo que ven los alumnos
nombre_corto: MAT-CURSO                   # único en todo Moodle; aparece en la barra de navegación
categoria: "Cursos / Materia"             # carpetas de Moodle, separadas por /
# categoria_idnumber: [cursos, materia]   # opcional; si no, se sacan del nombre (cursos, materia)

imagen: -definir-                         # PNG o JPG para la tarjeta del curso (ruta desde la raíz del repo)
fecha_inicio: -definir-                   # AAAA-MM-DD
fecha_fin: -definir-                      # AAAA-MM-DD, o déjalo en -definir- si no termina
visible: false                            # false mientras lo armas; true cuando los alumnos ya pueden entrar
idioma: ""                                # vacío = el del sitio (es_mx)

inscripcion:
  manual: true             # el profe inscribe a cada alumno
  autoinscripcion: false   # true = el alumno se inscribe solo con una clave
  # clave_env: CLAVE_MAT_CURSO   # nombre de la variable en tools/armar_moodle/.env con la clave (nunca la escribas aquí)

asistente:                 # asistente general del curso (sección de bienvenida)
  nombre: Asistente del curso
  url: -definir-

carpeta_temas: temas       # dónde están los tema.md, junto a este archivo
temas:                     # orden de las secciones; cada uno es temas/<ID>.md
  - T1
  - T2
---

## Resumen
Lo que se ve en la tarjeta del curso, antes de entrar. Una o dos líneas, en palabras sencillas.

## Bienvenida
Texto de arriba de la primera sección. Saluda y di para qué sirve el curso.

## Cómo entrar y moverte
1. Entra a la página de la academia con el usuario y la contraseña que te da tu profe.
2. Busca este curso en **Mis cursos**.
3. Cada tema es una sección. Ve en orden: video, guía, juego y asistente.

## Tu asistente
Qué hace el asistente y qué no hace (da pistas, nunca la respuesta).

## Avisos
Dónde aparecen los avisos de tu profe.

## Mapa de temas
Una línea arriba de la tabla de temas. La tabla se arma sola con los tema.md.
