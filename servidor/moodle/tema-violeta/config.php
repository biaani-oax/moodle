<?php
// Biaani · tema "Violeta": el azul violáceo de fondo, hijo de Boost.
// Toma las reglas de Aurora (guardadas en los ajustes de Boost por cli/configura.php) y solo cambia la paleta.
defined('MOODLE_INTERNAL') || die();

require_once(__DIR__ . '/lib.php');

$THEME->name = 'biaanivioleta';
$THEME->parents = ['boost'];
$THEME->sheets = [];
$THEME->editor_sheets = [];
$THEME->editor_scss = ['editor'];
$THEME->usefallback = true;
$THEME->scss = function($theme) {
    return theme_boost_get_main_scss_content($theme);
};
$THEME->prescsscallback = 'theme_biaanivioleta_get_pre_scss';
$THEME->extrascsscallback = 'theme_biaanivioleta_get_extra_scss';
$THEME->rendererfactory = 'theme_overridden_renderer_factory';
$THEME->requiredblocks = '';
$THEME->addblockposition = BLOCK_ADDBLOCK_POSITION_FLATNAV;
$THEME->iconsystem = \core\output\icon_system::FONTAWESOME;
$THEME->haseditswitch = true;
$THEME->usescourseindex = true;
$THEME->enable_dock = false;
$THEME->yuicssmodules = []; // sin esto Moodle agrega el CSS base de YUI y descuadra campos y listas
$THEME->activityheaderconfig = ['notitle' => true];
