<?php
// Configuración inicial de Biaani sobre un Moodle recién instalado. Se puede repetir sin problema.
//   php /opt/biaani/cli/configura.php
// Hace: zona horaria, idioma es_mx, colores y tipografía de la marca en Boost, logos desde el kit de marca.
define('CLI_SCRIPT', true);
require('/var/www/moodle/config.php');
require_once($CFG->libdir . '/clilib.php');
require_once($CFG->libdir . '/adminlib.php');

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
// Colores canon v1 del kit de marca (biaani-oax/biaani, kit-marca/marca/tokens.css).
$scsspre = <<<'SCSS'
// Marca Biaani (kit-marca/marca/tokens.css)
$carbon: #20201E;
$hueso: #F4EBDC;
$azul: #4B49E8;
$verde: #8AB801;
$naranja: #F16A3A;
$verde-tinta: #4F7000;
$naranja-tinta: #B83C00;

$primary: $azul;
$success: $verde-tinta;
$warning: $naranja;
$danger: $naranja-tinta;
$body-color: $carbon;

// Tipografía legible y delgada: Nunito para texto, Space Mono para código.
$mds-font-family-base: "Nunito";
$font-family-sans-serif: "Nunito", "Fira Sans", "Segoe UI", Roboto, Arial, sans-serif;
$font-family-monospace: "Space Mono", "Fira Code", "DejaVu Sans Mono", monospace;
$font-weight-normal: 400;
$font-weight-bold: 700;
$headings-font-weight: 700;
SCSS;

// Las fuentes (OFL) van dentro de la imagen en public/biaani/fuentes/: no dependen de Google Fonts
// y el compilador SCSS de Moodle no acepta @import de URLs externas.
$scss = <<<'SCSS'
@font-face { font-family: "Nunito"; src: url("/biaani/fuentes/Nunito-VF.woff2") format("woff2"); font-weight: 200 1000; font-style: normal; font-display: swap; }
@font-face { font-family: "Nunito"; src: url("/biaani/fuentes/Nunito-Italic-VF.woff2") format("woff2"); font-weight: 200 1000; font-style: italic; font-display: swap; }
@font-face { font-family: "Space Mono"; src: url("/biaani/fuentes/SpaceMono-Regular.woff2") format("woff2"); font-weight: 400; font-display: swap; }
@font-face { font-family: "Space Mono"; src: url("/biaani/fuentes/SpaceMono-Bold.woff2") format("woff2"); font-weight: 700; font-display: swap; }
body { letter-spacing: 0.005em; }
.navbar.fixed-top { border-bottom: 3px solid $azul; }
pre, code, kbd { font-size: 0.9em; }
SCSS;

set_config('brandcolor', '#4B49E8', 'theme_boost');
set_config('scsspre', $scsspre, 'theme_boost');
set_config('scss', $scss, 'theme_boost');
set_config('theme', 'boost');
$paso('Colores y tipografía de la marca aplicados al tema Boost');

// ---------- Logos (si el kit de marca está montado) ----------
$carpetalogos = getenv('BIAANI_LOGOS') ?: '/opt/biaani/marca/logo';
$logos = [
    'logo' => 'biaani-logo-claro.svg',         // logo grande (página de acceso, portada)
    'logocompact' => 'biaani-isotipo.svg',     // logo chico (barra superior)
    'favicon' => 'biaani-avatar.svg',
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
        $fs->delete_area_files($contexto->id, 'core_admin', $ajuste, 0);
        $fs->create_file_from_pathname([
            'contextid' => $contexto->id,
            'component' => 'core_admin',
            'filearea' => $ajuste,
            'itemid' => 0,
            'filepath' => '/',
            'filename' => $archivo,
        ], $ruta);
        set_config($ajuste, '/' . $archivo, 'core_admin');
        $paso("Logo '{$ajuste}' ← {$archivo}");
    }
} else {
    $paso("Sin kit de marca en {$carpetalogos}: se omiten los logos (ver servidor/README.md)");
}

theme_reset_all_caches();
purge_all_caches();
$paso('Listo');
