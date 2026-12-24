<?php
defined('MOODLE_INTERNAL') || die();

// Prioridad menor a la de Boost (100) para correr después y tener la última palabra.
$callbacks = [
    [
        'hook' => \core\hook\output\before_html_attributes::class,
        'callback' => [\theme_biaanivioleta\hook_listener::class, 'before_html_attributes'],
        'priority' => 50,
    ],
];
