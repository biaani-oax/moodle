<?php
// Configuración inicial de Biaani sobre un Moodle recién instalado. Se puede repetir sin problema.
//   php /opt/biaani/cli/configura.php [--tema=aurora|claro|violeta]
// Sin --tema respeta el tema que ya esté elegido; en una instalación nueva pone Aurora.
// Hace: zona horaria, idioma es_mx, colores y tipografía de la marca en Boost, logos desde el kit de marca.
define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/adminlib.php');

[$opciones] = cli_get_params(['tema' => null]);
$temas = [
    // nombre => [tema de Moodle, modo de color por omisión en Boost]
    'aurora' => ['boost', 'dark'],
    'claro' => ['boost', 'light'],
    'violeta' => ['biaanivioleta', 'dark'],
];
if ($opciones['tema'] !== null && !isset($temas[$opciones['tema']])) {
    cli_error('[biaani] Tema desconocido. Opciones: ' . implode(', ', array_keys($temas)));
}

$paso = function (string $texto) {
    mtrace('[biaani] ' . $texto);
};

// ---------- Región ----------
set_config('timezone', getenv('MOODLE_TIMEZONE') ?: 'America/Mexico_City');
set_config('forcetimezone', getenv('MOODLE_TIMEZONE') ?: 'America/Mexico_City');
set_config('country', 'MX');
set_config('calendar_startwday', 1); // la semana empieza en lunes
$paso('Zona horaria y país configurados');

// ---------- Idioma ----------
$idioma = getenv('MOODLE_LANG') ?: 'es_mx';
if ($idioma !== 'en') {
    try {
        $controlador = new \tool_langimport\controller();
        $controlador->install_languagepacks([$idioma]);
        get_string_manager()->reset_caches();
        if (get_string_manager()->translation_exists($idioma, false)) {
            set_config('lang', $idioma);
            $paso("Idioma {$idioma} instalado y puesto por omisión");
        } else {
            $paso("Aviso: no se pudo instalar el idioma {$idioma} (¿sin salida a internet?)");
        }
    } catch (\Throwable $e) {
        $paso('Aviso: error al instalar el idioma: ' . $e->getMessage());
    }
}

// ---------- Marca en el tema Boost ----------
// Paleta "Iris + Lavanda" (claro) y "Aurora" (oscuro). El SCSS vive en cli/tema/:
//   aurora-pre.scss  variables, antes de Bootstrap
//   aurora.scss      fuentes y reglas, después de Bootstrap
$scsspre = file_get_contents(__DIR__ . '/tema/aurora-pre.scss');
$scss = file_get_contents(__DIR__ . '/tema/aurora.scss');
if ($scsspre === false || $scss === false) {
    cli_error('[biaani] No encuentro el tema en ' . __DIR__ . '/tema');
}
set_config('brandcolor', '#4752C4', 'theme_boost');
set_config('scsspre', $scsspre, 'theme_boost');
set_config('scss', $scss, 'theme_boost');

// Modo oscuro nativo de Moodle 5.3 (todavía experimental).
// Cada persona puede cambiar a claro o automático desde el menú de la barra superior.
set_config('enablecolourmodes', 1, 'theme_boost');

// Tema inicial del sitio. Los tres quedan instalados; se cambia con scripts/tema.sh.
$tema = $opciones['tema'] ?? (get_config('theme_boost', 'biaanitema') ? null : 'aurora');
if ($tema !== null) {
    [$temamoodle, $modo] = $temas[$tema];
    set_config('theme', $temamoodle);
    set_config('defaultcolourmode', $modo, 'theme_boost');
    set_config('biaanitema', $tema, 'theme_boost');
    $paso("Tema del sitio: {$tema}");
}

// Portadas automáticas de los cursos sin imagen: colores de la paleta.
$portadas = ['#4752C4', '#3F7360', '#AE6036', '#5865F2', '#5E8F78', '#2A315A', '#4752C4', '#3F7360', '#AE6036', '#5865F2'];
foreach ($portadas as $i => $color) {
    set_config('coursecolor' . ($i + 1), $color, 'core_admin');
}
$paso('Temas instalados: aurora, claro y violeta');

// ---------- Logos (si el kit de marca está montado) ----------
// Salen del kit de marca y se recolorean aquí a Aurora. Llevan su propio fondo oscuro, así que
// se ven bien en los dos modos. Cuando el kit traiga ya estos colores, el recoloreo no cambia nada.
$carpetalogos = getenv('BIAANI_LOGOS') ?: '/opt/biaani/marca/logo';
$logos = [
    'logo' => 'biaani-logo-oscuro-fondo.svg',  // logo grande (página de acceso, portada)
    'logocompact' => 'biaani-isotipo.svg',     // logo chico (barra superior)
    'favicon' => 'biaani-avatar.svg',
];
$coloreslogo = [
    'carbon' => '#10142A',
    'hueso' => '#E3E7FF',
    'azul' => '#6E7BFF',
    'verde' => '#9CDCC0',
    'naranja' => '#FF9F6B',
];
if (is_dir($carpetalogos)) {
    $fs = get_file_storage();
    $contexto = context_system::instance();
    foreach ($logos as $ajuste => $archivo) {
        $ruta = "{$carpetalogos}/{$archivo}";
        if (!is_readable($ruta)) {
            $paso("Aviso: no encuentro {$ruta}");
            continue;
        }
        $svg = file_get_contents($ruta);
        foreach ($coloreslogo as $clase => $color) {
            $svg = preg_replace('/\.' . $clase . '\{fill:#[0-9A-Fa-f]{3,8}\}/', ".{$clase}{fill:{$color}}", $svg);
        }
        // Sin ancho y alto propios, la barra superior dibuja el SVG con tamaño cero.
        if (preg_match('/<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"/', $svg, $caja) && !preg_match('/<svg[^>]*\swidth=/', $svg)) {
            $svg = preg_replace('/<svg /', "<svg width=\"{$caja[1]}\" height=\"{$caja[2]}\" ", $svg, 1);
        }
        $fs->delete_area_files($contexto->id, 'core_admin', $ajuste, 0);
        $fs->create_file_from_string([
            'contextid' => $contexto->id,
            'component' => 'core_admin',
            'filearea' => $ajuste,
            'itemid' => 0,
            'filepath' => '/',
            'filename' => $archivo,
        ], $svg);
        set_config($ajuste, '/' . $archivo, 'core_admin');
        $paso("Logo '{$ajuste}' ← {$archivo}");
    }
} else {
    $paso("Sin kit de marca en {$carpetalogos}: se omiten los logos (ver servidor/README.md)");
}

theme_reset_all_caches();
purge_all_caches();
$paso('Listo');
