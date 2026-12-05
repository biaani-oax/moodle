# Conectar los retos con Moodle (CodeRunner)

**Estado:** instrucciones, no instalado. El servidor de Moodle se reinstala con Ubuntu 24.04 la semana del 2026-12-07; esto va **después** de que Moodle esté arriba. Fuentes en `investigacion.md` §2.

## Recomendación por fases
| Fase | Qué se usa | Por qué |
|---|---|---|
| **Ahora** | `pytest` en la computadora del alumno + `scripts/verificar.py` | Ya funciona, sin internet y sin servidor. |
| Cuando Moodle esté estable | CodeRunner + Jobe para **cuestionarios cortos** entre sábados | Calificación automática y registro de intentos en Moodle. |
| Después, si hace falta | Exportar todos los retos a CodeRunner con un script | Solo si los cuestionarios funcionan en la práctica. |

> **Ojo con el alcance:** montar un autograder perfecto no es la meta de esta fase. La meta es que el alumno vea su reto en verde en clase.

## Instalación (resumen)
1. **Jobe en una máquina aparte** (CodeRunner lo recomienda; si solo hay un servidor, puede ir en el mismo con Docker, pero con riesgo):
   ```
   sudo docker run -d -p 4000:80 --name jobe trampgeek/jobeinabox:latest
   ```
   Probar: `curl http://<ip-jobe>:4000/jobe/index.php/restapi/languages` debe listar `python3`.
2. **En Moodle:** instalar el plugin `qtype_coderunner` (y su dependencia `qbehaviour_adaptive_adapted_for_coderunner`) desde *Administración del sitio > Extensiones*. Verificar que la versión del plugin soporte la versión de Moodle instalada ⚠️.
3. *Administración del sitio > Extensiones > Tipos de pregunta > CodeRunner*: poner la dirección del servidor Jobe (`<ip-jobe>:4000`).
4. *Administración del sitio > Seguridad > Seguridad HTTP*: agregar `4000` a **cURL allowed ports** y, si Jobe está en la red interna, quitar su IP de **cURL blocked hosts**.

## Cómo se traduce un reto de este repo a CodeRunner
| Nuestro reto | CodeRunner |
|---|---|
| `enunciado.md` | Texto de la pregunta |
| `alumno.py` | «Answer box preload» (lo que ve el alumno al abrir) |
| `solucion.py` | «Answer» (CodeRunner la valida contra los casos al guardar) |
| Cada `assert mod.f(x) == y` | Un caso: *Test* = `print(f(x))`, *Expected* = `y` |
| Problemas `casos/*.in` / `*.out` (avanzado) | Tipo `python3` con *Standard input* = `.in` y *Expected* = `.out` |
| Retos con IA (modelo como parámetro) | Tipo `python3`; el modelo de mentiras va en el *Template* de la pregunta. Jobe no tiene GPU ni internet: los modelos reales nunca corren en CodeRunner |

Ejemplo (PY4-R01): tipo `python3`, caso `print(precio_total(2, 30))` → `60`; caso `print(precio_total(0.25, 18.5))` → `4.62`.

**Pendiente:** script `exportar_coderunner.py` que genere el XML de Moodle a partir de las carpetas de retos (solo si se decide usar CodeRunner).
