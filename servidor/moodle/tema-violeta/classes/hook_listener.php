<?php
namespace theme_biaanivioleta;

use core\hook\output\before_html_attributes;

/**
 * Este tema tiene un solo modo: siempre usa las reglas del modo oscuro con la paleta violeta.
 */
class hook_listener {
    /**
     * Fija el modo de color de la página, sin importar lo que cada persona eligió en Boost.
     *
     * @param before_html_attributes $hook
     */
    public static function before_html_attributes(before_html_attributes $hook): void {
        global $PAGE;

        if ($PAGE->theme->name !== 'biaanivioleta') {
            return;
        }
        $hook->add_attribute('data-bs-theme', 'dark');
        $hook->add_attribute('data-colourmode', 'dark');
    }
}
