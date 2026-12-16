#!/bin/bash
# Arranque del contenedor de Moodle.
#   - Espera a PostgreSQL.
#   - Rol "web" (por omisión): si la base está vacía instala Moodle; si ya existe, aplica la actualización pendiente.
#   - Rol "cron": espera a que Moodle esté instalado y corre el cron cada minuto.
set -euo pipefail

ROL="${MOODLE_ROL:-web}"
cd /var/www/moodle

chown www-data:www-data /var/www/moodledata
como_www() { su -s /bin/bash www-data -c "$*"; }

echo "[biaani] Esperando a PostgreSQL en ${MOODLE_DB_HOST:-db}..."
for i in $(seq 1 60); do
    set +e; php /opt/biaani/cli/estado.php; estado=$?; set -e
    [ "$estado" -ne 2 ] && break
    sleep 2
done
[ "$estado" -eq 2 ] && { echo "[biaani] No hay conexión con PostgreSQL" >&2; exit 1; }

if [ "$ROL" = "cron" ]; then
    until php /opt/biaani/cli/estado.php; do
        echo "[biaani] cron: Moodle aún no está instalado, espero 30 s"; sleep 30
    done
    echo "[biaani] cron: corriendo admin/cli/cron.php cada minuto"
    while true; do
        como_www "php admin/cli/cron.php --keep-alive=59" || echo "[biaani] cron terminó con error $?"
        sleep 1
    done
fi

if [ "$estado" -eq 1 ]; then
    : "${MOODLE_ADMIN_PASSWORD:?Falta MOODLE_ADMIN_PASSWORD en .env}"
    echo "[biaani] Base vacía: instalando Moodle..."
    como_www "php admin/cli/install_database.php --agree-license \
        --lang=en \
        --fullname=$(printf %q "${MOODLE_SITE_NAME:-Biaani}") \
        --shortname=$(printf %q "${MOODLE_SITE_SHORTNAME:-biaani}") \
        --summary=$(printf %q "${MOODLE_SITE_SUMMARY:-}") \
        --adminuser=$(printf %q "${MOODLE_ADMIN_USER:-admin}") \
        --adminpass=$(printf %q "${MOODLE_ADMIN_PASSWORD}") \
        --adminemail=$(printf %q "${MOODLE_ADMIN_EMAIL:-admin@example.com}") \
        --supportemail=$(printf %q "${MOODLE_ADMIN_EMAIL:-admin@example.com}")"
    como_www "php /opt/biaani/cli/configura.php" || echo "[biaani] Aviso: la configuración inicial falló; se puede repetir con scripts/configurar.sh"
elif [ "${MOODLE_AUTO_UPGRADE:-1}" = "1" ]; then
    echo "[biaani] Moodle instalado: revisando actualizaciones pendientes..."
    como_www "php admin/cli/upgrade.php --non-interactive" || echo "[biaani] Aviso: upgrade.php devolvió error"
fi

exec "$@"
