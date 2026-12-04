<?php  // Configuración de Moodle para Biaani. Todo sale de variables de entorno (ver servidor/.env.example).
unset($CFG);
global $CFG;
$CFG = new stdClass();

$env = function (string $nombre, $omision = null) {
    $valor = getenv($nombre);
    return ($valor === false || $valor === '') ? $omision : $valor;
};

$CFG->dbtype    = 'pgsql';
$CFG->dblibrary = 'native';
$CFG->dbhost    = $env('MOODLE_DB_HOST', 'db');
$CFG->dbname    = $env('MOODLE_DB_NAME', 'moodle');
$CFG->dbuser    = $env('MOODLE_DB_USER', 'moodle');
$CFG->dbpass    = $env('MOODLE_DB_PASSWORD', '');
$CFG->prefix    = 'mdl_';
$CFG->dboptions = ['dbpersist' => 0, 'dbport' => (int) $env('MOODLE_DB_PORT', 5432), 'dbsocket' => ''];

$CFG->wwwroot   = rtrim($env('MOODLE_URL', 'http://localhost:8080'), '/');
$CFG->dataroot  = '/var/www/moodledata';
$CFG->admin     = 'admin';
$CFG->directorypermissions = 02770;

// Detrás de un proxy (Caddy, Tailscale Funnel o Cloudflare) que termina HTTPS.
if ($env('MOODLE_SSLPROXY', '0') === '1') {
    $CFG->sslproxy = true;
}

// Apache manda todo lo que no existe a r.php (FallbackResource), así que el router está configurado.
$CFG->routerconfigured = true;

// Sesiones en Redis si está configurado (servicio "redis" del compose).
if ($redis = $env('MOODLE_REDIS_HOST')) {
    $CFG->session_handler_class = '\core\session\redis';
    $CFG->session_redis_host = $redis;
    $CFG->session_redis_port = 6379;
    $CFG->session_redis_prefix = 'mdl_sess_';
    $CFG->session_redis_acquire_lock_timeout = 120;
    $CFG->session_redis_lock_expire = 7200;
}

// Rutas de programas del sistema (instalados en la imagen)
$CFG->pathtogs  = '/usr/bin/gs';
$CFG->pathtodot = '/usr/bin/dot';

// Correo saliente (opcional)
if ($smtp = $env('MOODLE_SMTP_HOST')) {
    $CFG->smtphosts    = $smtp;
    $CFG->smtpuser     = $env('MOODLE_SMTP_USER', '');
    $CFG->smtppass     = $env('MOODLE_SMTP_PASSWORD', '');
    $CFG->smtpsecure   = $env('MOODLE_SMTP_SECURE', 'tls');
    $CFG->noreplyaddress = $env('MOODLE_NOREPLY', '');
}

// Las actualizaciones de código se hacen reconstruyendo la imagen, no desde la web.
$CFG->disableupdateautodeploy = true;
$CFG->preventexecpath = true;

if ($env('MOODLE_DEBUG', '0') === '1') {
    @error_reporting(E_ALL | E_STRICT);
    @ini_set('display_errors', '1');
    $CFG->debug = (E_ALL | E_STRICT);
    $CFG->debugdisplay = 1;
}

require_once(__DIR__ . '/lib/setup.php');
// Sin etiqueta de cierre de PHP a propósito (evita espacios en blanco accidentales).
