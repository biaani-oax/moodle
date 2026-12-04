<?php
// Responde por código de salida: 0 = Moodle ya instalado, 1 = base vacía, 2 = no hay conexión.
// No carga Moodle (config.php fallaría con la base vacía); solo pregunta a PostgreSQL.
$h = getenv('MOODLE_DB_HOST') ?: 'db';
$p = getenv('MOODLE_DB_PORT') ?: '5432';
$n = getenv('MOODLE_DB_NAME') ?: 'moodle';
$u = getenv('MOODLE_DB_USER') ?: 'moodle';
$w = getenv('MOODLE_DB_PASSWORD') ?: '';
$c = @pg_connect(sprintf("host=%s port=%s dbname=%s user=%s password=%s connect_timeout=3",
    $h, $p, $n, $u, addcslashes($w, "' \\")));
if (!$c) {
    exit(2);
}
$r = pg_query($c, "SELECT 1 FROM information_schema.tables WHERE table_name = 'mdl_config'");
exit(pg_num_rows($r) > 0 ? 0 : 1);
