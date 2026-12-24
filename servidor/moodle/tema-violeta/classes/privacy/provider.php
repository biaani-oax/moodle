<?php
namespace theme_biaanivioleta\privacy;

/**
 * Este tema no guarda datos personales.
 */
class provider implements \core_privacy\local\metadata\null_provider {
    /**
     * Motivo por el que no hay datos.
     *
     * @return string
     */
    public static function get_reason(): string {
        return 'privacy:metadata';
    }
}
