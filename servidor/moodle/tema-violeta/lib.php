<?php
// Biaani · tema "Violeta": funciones del tema.
defined('MOODLE_INTERNAL') || die();

/**
 * Variables: primero la paleta violeta y luego las de Aurora, que no pisan lo ya definido.
 *
 * @param theme_config $theme
 * @return string
 */
function theme_biaanivioleta_get_pre_scss($theme) {
    return file_get_contents(__DIR__ . '/scss/violeta-pre.scss') . "\n" . get_config('theme_boost', 'scsspre');
}

/**
 * Reglas: las de Aurora más lo propio de este tema.
 *
 * @param theme_config $theme
 * @return string
 */
function theme_biaanivioleta_get_extra_scss($theme) {
    return get_config('theme_boost', 'scss') . "\n" . file_get_contents(__DIR__ . '/scss/violeta.scss');
}
