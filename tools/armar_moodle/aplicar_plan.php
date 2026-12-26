<?php
// Aplica en Moodle el plan que arma armar_curso.py (plan.json + carpeta archivos/).
//
// Uso (en el servidor, como el usuario web):
//   sudo -u www-data php8.4 aplicar_plan.php --moodle /var/www/moodle --plan /tmp/armar-x/plan.json --seco
//   sudo -u www-data php8.4 aplicar_plan.php --moodle /var/www/moodle --plan /tmp/armar-x/plan.json
//
// --seco  solo dice qué cambiaría; no escribe nada.
// Idempotente: busca el curso por su idnumber y cada actividad por el idnumber de la actividad.
// Nunca borra secciones ni actividades hechas a mano; solo quita sus propias notas "pendiente"
// (etiquetas cuyo idnumber termina en ":pendiente") cuando la pieza ya está lista.
// Usa la API interna de Moodle (como moodle-server/scripts/moodle-datos-prueba.php), sin servicios web.

define('CLI_SCRIPT', true);

$opciones = getopt('', ['moodle:', 'plan:', 'seco']);
if (empty($opciones['moodle']) || empty($opciones['plan'])) {
    fwrite(STDERR, "Uso: php aplicar_plan.php --moodle /var/www/moodle --plan plan.json [--seco]\n");
    exit(2);
}
$SECO = isset($opciones['seco']);
$rutaplan = realpath($opciones['plan']);
$carpetaarchivos = dirname($rutaplan) . '/archivos';
require(rtrim($opciones['moodle'], '/') . '/config.php');
require_once($CFG->dirroot . '/course/lib.php');
require_once($CFG->dirroot . '/course/modlib.php');
require_once($CFG->libdir . '/resourcelib.php');
require_once($CFG->libdir . '/enrollib.php');
require_once($CFG->libdir . '/filelib.php');
require_once($CFG->libdir . '/completionlib.php');

\core\session\manager::set_user(get_admin());

$plan = json_decode(file_get_contents($rutaplan));
if (!$plan || ($plan->version ?? 0) != 1) {
    fwrite(STDERR, "El plan no se pudo leer o es de otra versión.\n");
    exit(2);
}

$cuenta = ['+' => 0, '~' => 0, '=' => 0, '-' => 0, '!' => 0];
function reporta(string $signo, string $texto): void {
    global $cuenta, $SECO;
    $cuenta[$signo]++;
    $verbo = ['+' => $SECO ? 'crearía' : 'creado', '~' => $SECO ? 'cambiaría' : 'cambiado',
              '=' => 'igual', '-' => $SECO ? 'quitaría' : 'quitado', '!' => 'aviso'][$signo];
    echo "  $signo [$verbo] $texto\n";
}

function fecha(?string $s): int {
    if (!$s) {
        return 0;
    }
    $d = new DateTime($s, core_date::get_server_timezone_object());
    return $d->getTimestamp();
}

$DISPLAY = ['abrir' => RESOURCELIB_DISPLAY_AUTO, 'incrustar' => RESOURCELIB_DISPLAY_EMBED,
            'nueva' => RESOURCELIB_DISPLAY_NEW, 'descargar' => RESOURCELIB_DISPLAY_DOWNLOAD];

// ------------------------------------------------------------------ categoría
echo ($SECO ? "EN SECO (no se escribe nada)\n" : "APLICANDO\n");
echo "Categoría\n";
$padre = 0;
$categoriaid = 0;
foreach ($plan->categoria as $c) {
    $id = $DB->get_field('course_categories', 'id', ['idnumber' => $c->idnumber]);
    if ($id) {
        reporta('=', "categoría {$c->nombre}");
    } else {
        reporta('+', "categoría {$c->nombre} (idnumber {$c->idnumber})");
        if (!$SECO) {
            $id = core_course_category::create(['name' => $c->nombre, 'parent' => $padre, 'idnumber' => $c->idnumber])->id;
        }
    }
    $padre = $categoriaid = (int)$id;
}

// ------------------------------------------------------------------ curso
$pc = $plan->curso;
echo "Curso\n";
$curso = $DB->get_record('course', ['idnumber' => $pc->idnumber]);
$otro = $DB->get_record('course', ['shortname' => $pc->nombre_corto]);
if ($otro && (!$curso || $otro->id != $curso->id)) {
    fwrite(STDERR, "Ya existe otro curso con el nombre corto {$pc->nombre_corto} (id {$otro->id}) y otro idnumber. "
        . "Cambia nombre_corto en curso.md o pon idnumber {$pc->idnumber} a ese curso.\n");
    exit(1);
}
$datoscurso = [
    'fullname' => $pc->nombre, 'shortname' => $pc->nombre_corto, 'idnumber' => $pc->idnumber,
    'summary' => $pc->resumen, 'summaryformat' => FORMAT_HTML, 'format' => 'topics',
    'startdate' => $pc->fecha_inicio ? fecha($pc->fecha_inicio) : ($curso->startdate ?? usergetmidnight(time())),
    'enddate' => fecha($pc->fecha_fin), 'visible' => $pc->visible ? 1 : 0, 'enablecompletion' => 1,
    'showcompletionconditions' => 1, 'lang' => (string)$pc->idioma,
];
if ($categoriaid) {
    $datoscurso['category'] = $categoriaid;
}
if (!$curso) {
    reporta('+', "curso {$pc->nombre} ({$pc->nombre_corto})");
    if ($SECO) {
        $curso = null;
    } else {
        $datoscurso['category'] = $categoriaid ?: core_course_category::get_default()->id;
        $curso = create_course((object)$datoscurso);
    }
} else {
    $cambios = [];
    foreach ($datoscurso as $k => $v) {
        if ((string)$curso->$k !== (string)$v) {
            $cambios[] = $k;
        }
    }
    if ($cambios) {
        reporta('~', "curso {$pc->nombre_corto}: " . implode(', ', $cambios));
        if (!$SECO) {
            update_course((object)(['id' => $curso->id] + $datoscurso));
            $curso = $DB->get_record('course', ['id' => $curso->id]);
        }
    } else {
        reporta('=', "curso {$pc->nombre_corto}");
    }
}

// Imagen del curso
if (!empty($pc->imagen) && $curso) {
    $ctx = context_course::instance($curso->id);
    $fs = get_file_storage();
    $ruta = "$carpetaarchivos/{$pc->imagen}";
    $actual = array_values($fs->get_area_files($ctx->id, 'course', 'overviewfiles', 0, 'id', false));
    if ($actual && $actual[0]->get_contenthash() === sha1_file($ruta)) {
        reporta('=', 'imagen del curso');
    } else {
        reporta($actual ? '~' : '+', 'imagen del curso');
        if (!$SECO) {
            $fs->delete_area_files($ctx->id, 'course', 'overviewfiles');
            $fs->create_file_from_pathname(['contextid' => $ctx->id, 'component' => 'course', 'filearea' => 'overviewfiles',
                'itemid' => 0, 'filepath' => '/', 'filename' => preg_replace('/^[0-9a-f]{12}-/', '', $pc->imagen)], $ruta);
        }
    }
} elseif (!empty($pc->imagen)) {
    reporta('+', 'imagen del curso');
}

// ------------------------------------------------------------------ inscripción
echo "Inscripción\n";
if ($curso) {
    $instancias = enrol_get_instances($curso->id, false);
    $porplugin = [];
    foreach ($instancias as $i) {
        $porplugin[$i->enrol][] = $i;
    }
    if ($plan->inscripcion->manual && empty($porplugin['manual'])) {
        reporta('+', 'inscripción manual');
        if (!$SECO) {
            enrol_get_plugin('manual')->add_default_instance($curso);
        }
    } else {
        reporta('=', 'inscripción manual (' . ($plan->inscripcion->manual ? 'activa' : 'sin cambios') . ')');
    }
    $self = enrol_get_plugin('self');
    $clave = $plan->inscripcion->clave ?? '';
    if ($plan->inscripcion->autoinscripcion) {
        if (empty($porplugin['self'])) {
            reporta('+', 'autoinscripción' . ($clave ? ' con clave' : ' SIN clave'));
            if (!$SECO) {
                $self->add_instance($curso, ['status' => ENROL_INSTANCE_ENABLED, 'password' => $clave, 'customint6' => 1,
                    'roleid' => $DB->get_field('role', 'id', ['shortname' => 'student'])]);
            }
        } else {
            $i = $porplugin['self'][0];
            if ((int)$i->status !== ENROL_INSTANCE_ENABLED || (string)$i->password !== (string)$clave) {
                reporta('~', 'autoinscripción (se activa o cambia la clave)');
                if (!$SECO) {
                    $nuevo = clone $i; // update_instance espera todos los campos de la instancia
                    $nuevo->status = ENROL_INSTANCE_ENABLED;
                    $nuevo->password = $clave;
                    $nuevo->customint6 = 1;
                    $self->update_instance($i, $nuevo);
                }
            } else {
                reporta('=', 'autoinscripción');
            }
        }
    } else {
        reporta('=', 'autoinscripción: no se usa (no se toca la que haya)');
    }
} else {
    reporta('+', 'inscripción manual' . ($plan->inscripcion->autoinscripcion ? ' y autoinscripción' : ''));
}

// ------------------------------------------------------------------ secciones y actividades
$modulos = [];
if ($curso) {
    foreach ($DB->get_records_select('course_modules', "course = ? AND idnumber <> ''", [$curso->id]) as $cm) {
        $modulos[$cm->idnumber] = $cm;
    }
    // Avisos (foro de novedades): Moodle lo crea con su nombre en el idioma del sitio.
    if (!$SECO) {
        require_once($CFG->dirroot . '/mod/forum/lib.php');
        forum_get_course_forum($curso->id, 'news');
    }
}
$total = count($plan->secciones);
if ($curso && !$SECO) {
    course_create_sections_if_missing($curso, range(0, $total - 1));
}

/** Borra una actividad. Desde Moodle 5.2 se usa formatactions; antes, course_delete_module. */
function borrar_cm($curso, int $cmid): void {
    if (class_exists('\\core_courseformat\\formatactions')
            && method_exists('\\core_courseformat\\local\\cmactions', 'delete')) {
        \core_courseformat\formatactions::cm($curso)->delete($cmid);
    } else {
        course_delete_module($cmid);
    }
}

/** Mueve una actividad al final de una sección (formatactions en 5.2+, moveto_module antes). */
function mover_cm($curso, int $cmid, stdClass $seccion): void {
    global $DB;
    if (class_exists('\\core_courseformat\\formatactions')
            && method_exists('\\core_courseformat\\local\\cmactions', 'move_end_section')) {
        \core_courseformat\formatactions::cm($curso)->move_end_section($cmid, $seccion->id);
    } else {
        moveto_module($DB->get_record('course_modules', ['id' => $cmid]), $seccion);
    }
}

function borrador_con_archivo(string $ruta, string $nombre): int {
    global $USER;
    $item = file_get_unused_draft_itemid();
    get_file_storage()->create_file_from_pathname(['contextid' => context_user::instance($USER->id)->id,
        'component' => 'user', 'filearea' => 'draft', 'itemid' => $item, 'filepath' => '/', 'filename' => $nombre], $ruta);
    return $item;
}

function archivo_actual(int $cmid): ?stored_file {
    $files = get_file_storage()->get_area_files(context_module::instance($cmid)->id, 'mod_resource', 'content', 0,
        'sortorder DESC, id ASC', false);
    return $files ? reset($files) : null;
}

/** Arma el objeto que piden create_module y update_module. */
function info_modulo($m, $curso, int $seccion): stdClass {
    global $DISPLAY, $carpetaarchivos;
    $tipo = $m->tipo;
    $i = (object)[
        'modulename' => $tipo, 'course' => $curso->id, 'section' => $seccion,
        'visible' => (int)($m->visible ?? 1), 'visibleoncoursepage' => 1, 'cmidnumber' => $m->idnumber,
        'introeditor' => ['text' => $m->intro ?? '', 'format' => FORMAT_HTML, 'itemid' => file_get_unused_draft_itemid()],
        'showdescription' => $tipo === 'label' ? 0 : 1,
        'completion' => $tipo === 'label' ? COMPLETION_TRACKING_NONE : COMPLETION_TRACKING_MANUAL,
    ];
    if ($tipo !== 'label') {
        $i->name = $m->nombre;
    }
    $disp = $DISPLAY[$m->mostrar ?? 'abrir'] ?? RESOURCELIB_DISPLAY_AUTO;
    switch ($tipo) {
        case 'url':
            $i->externalurl = $m->url;
            $i->display = $disp;
            $i->printintro = 1;
            break;
        case 'page':
            $i->content = $m->contenido;
            $i->contentformat = FORMAT_HTML;
            $i->page = ['text' => $m->contenido, 'format' => FORMAT_HTML, 'itemid' => 0]; // page_update_instance lo pide así
            $i->display = RESOURCELIB_DISPLAY_OPEN;
            $i->printintro = 0;
            $i->printlastmodified = 0;
            break;
        case 'resource':
            $i->display = $disp;
            $i->printintro = 1;
            $i->showsize = 1;
            $i->showtype = 1;
            $i->files = borrador_con_archivo("$carpetaarchivos/{$m->archivo}", preg_replace('/^[0-9a-f]{12}-/', '', $m->archivo));
            break;
        case 'lti':
            $i->typeid = (int)$m->lti_tipo;
            $i->toolurl = $m->url;
            $i->instructorchoiceacceptgrades = 1;
            $i->launchcontainer = 1; // por omisión del tipo
            break;
    }
    return $i;
}

/** Devuelve la lista de campos que difieren entre lo que hay y lo que pide el plan. */
function diferencias($m, stdClass $cm, int $seccionid): array {
    global $DB, $DISPLAY, $carpetaarchivos;
    $dif = [];
    if ($cm->section != $seccionid) {
        $dif[] = 'sección';
    }
    if ((int)$cm->visible !== (int)($m->visible ?? 1)) {
        $dif[] = 'visible';
    }
    $mod = $DB->get_field('modules', 'name', ['id' => $cm->module]);
    if ($mod !== $m->tipo) {
        return ['tipo de actividad (' . $mod . ' → ' . $m->tipo . '): cámbiala a mano o bórrala'];
    }
    $inst = $DB->get_record($mod, ['id' => $cm->instance]);
    if ($mod !== 'label' && $inst->name !== $m->nombre) {
        $dif[] = 'nombre';
    }
    if (trim((string)$inst->intro) !== trim((string)($m->intro ?? ''))) {
        $dif[] = 'descripción';
    }
    $disp = $DISPLAY[$m->mostrar ?? 'abrir'] ?? RESOURCELIB_DISPLAY_AUTO;
    if ($mod === 'url' && ($inst->externalurl !== $m->url || (int)$inst->display !== $disp)) {
        $dif[] = 'dirección o forma de mostrar';
    }
    if ($mod === 'page' && trim($inst->content) !== trim($m->contenido)) {
        $dif[] = 'contenido';
    }
    if ($mod === 'resource') {
        $f = archivo_actual($cm->id);
        if (!$f || $f->get_contenthash() !== sha1_file("$carpetaarchivos/{$m->archivo}")) {
            $dif[] = 'archivo';
        }
        if ((int)$inst->display !== $disp) {
            $dif[] = 'forma de mostrar';
        }
    }
    if ($mod === 'lti' && ($inst->toolurl !== $m->url || (int)$inst->typeid !== (int)$m->lti_tipo)) {
        $dif[] = 'herramienta';
    }
    return $dif;
}

foreach ($plan->secciones as $s) {
    echo "Sección {$s->numero}: {$s->nombre}\n";
    $sec = $curso ? $DB->get_record('course_sections', ['course' => $curso->id, 'section' => $s->numero]) : null;
    if (!$sec) {
        reporta('+', 'sección');
    } else {
        $dif = [];
        if ((string)$sec->name !== (string)$s->nombre) $dif[] = 'nombre';
        if (trim((string)$sec->summary) !== trim((string)$s->resumen)) $dif[] = 'resumen';
        if ((int)$sec->visible !== (int)$s->visible) $dif[] = 'visible';
        if ($dif) {
            reporta('~', 'sección: ' . implode(', ', $dif));
            if (!$SECO) {
                course_update_section($curso, $sec, ['name' => $s->nombre, 'summary' => $s->resumen,
                    'summaryformat' => FORMAT_HTML, 'visible' => $s->visible ? 1 : 0]);
                $sec = $DB->get_record('course_sections', ['id' => $sec->id]);
            }
        } else {
            reporta('=', 'sección');
        }
    }
    $orden = [];
    foreach ($s->modulos as $m) {
        $etiqueta = $m->tipo . ': ' . ($m->nombre ?? mb_substr(trim(preg_replace('/\s+/u', ' ', strip_tags(str_replace('<', ' <', $m->intro)))), 0, 70));
        $cm = $modulos[$m->idnumber] ?? null;
        if (!$cm) {
            reporta('+', $etiqueta . (empty($m->visible) && isset($m->visible) ? ' (solo profe)' : ''));
            if (!$SECO && $curso) {
                $nuevo = create_module(info_modulo($m, $curso, $s->numero));
                $modulos[$m->idnumber] = $DB->get_record('course_modules', ['id' => $nuevo->coursemodule]);
            }
        } else {
            $dif = diferencias($m, $cm, (int)($sec->id ?? 0));
            $soloseccion = $dif === ['sección'];
            if (!$dif) {
                reporta('=', $etiqueta);
            } elseif (str_starts_with($dif[0], 'tipo de actividad')) {
                reporta('!', "$etiqueta: {$dif[0]}");
            } else {
                reporta('~', "$etiqueta: " . implode(', ', $dif));
                if (!$SECO) {
                    if (!$soloseccion) {
                        $info = info_modulo($m, $curso, $s->numero);
                        $info->coursemodule = $cm->id;
                        if (in_array($m->tipo, ['page', 'resource'])) {
                            $info->revision = (int)$DB->get_field($m->tipo, 'revision', ['id' => $cm->instance]);
                        }
                        update_module($info);
                    }
                    if (in_array('sección', $dif)) {
                        mover_cm($curso, (int)$cm->id, $sec);
                    }
                    $modulos[$m->idnumber] = $DB->get_record('course_modules', ['id' => $cm->id]);
                }
            }
        }
        if (isset($modulos[$m->idnumber])) {
            $orden[] = (int)$modulos[$m->idnumber]->id;
        }
    }
    // Orden dentro de la sección: el del plan. Lo agregado a mano se queda al final.
    if ($curso && $sec && $orden) {
        $sec = $DB->get_record('course_sections', ['id' => $sec->id]);
        $actual = array_values(array_filter(array_map('intval', explode(',', (string)$sec->sequence)),
            fn($id) => in_array($id, $orden)));
        if ($actual !== $orden) {
            reporta('~', 'orden de las actividades');
            if (!$SECO) {
                $resto = array_diff(array_map('intval', explode(',', (string)$sec->sequence)), $orden);
                $DB->set_field('course_sections', 'sequence', implode(',', array_merge($orden, array_filter($resto))),
                    ['id' => $sec->id]);
                rebuild_course_cache($curso->id, true);
            }
        }
    }
}

// Notas de pendiente que ya no hacen falta
echo "Limpieza\n";
foreach ($plan->quitar_pendientes as $idn) {
    if (!str_ends_with($idn, ':pendiente') || empty($modulos[$idn])) {
        continue;
    }
    $cm = $modulos[$idn];
    if ($DB->get_field('modules', 'name', ['id' => $cm->module]) !== 'label') {
        reporta('!', "$idn no es una etiqueta; no la toco");
        continue;
    }
    reporta('-', "nota de pendiente $idn");
    if (!$SECO) {
        borrar_cm($curso, (int)$cm->id);
    }
}

if ($curso && !$SECO) {
    rebuild_course_cache($curso->id, true);
}
// Secciones sobrantes: se avisan, no se borran.
if ($curso) {
    $max = $DB->get_field_sql('SELECT MAX(section) FROM {course_sections} WHERE course = ?', [$curso->id]);
    if ($max >= $total) {
        reporta('!', 'el curso tiene ' . ($max - $total + 1) . " sección(es) de más al final; no se borran");
    }
}

if ($SECO) {
    printf("\nResumen: %d por crear, %d por cambiar, %d iguales, %d por quitar, %d avisos. (en seco: nada se escribió)\n",
        $cuenta['+'], $cuenta['~'], $cuenta['='], $cuenta['-'], $cuenta['!']);
} else {
    printf("\nResumen: %d creados, %d cambiados, %d iguales, %d quitados, %d avisos.\n",
        $cuenta['+'], $cuenta['~'], $cuenta['='], $cuenta['-'], $cuenta['!']);
}
if ($curso) {
    echo "Curso: {$CFG->wwwroot}/course/view.php?id={$curso->id}\n";
}
