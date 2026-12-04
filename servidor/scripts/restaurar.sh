#!/bin/bash
# Restaura un respaldo hecho con respaldar.sh. BORRA la base y los archivos actuales.
#   ./scripts/restaurar.sh respaldos/2026-12-10_0315
set -euo pipefail
cd "$(dirname "$0")/.."
ORIGEN="${1:?Uso: restaurar.sh <carpeta-del-respaldo>}"
[ -f "$ORIGEN/moodle.dump" ] && [ -f "$ORIGEN/moodledata.tar.gz" ] || { echo "Respaldo incompleto en $ORIGEN"; exit 1; }
read -r -p "Esto reemplaza la base y los archivos de Moodle por los de $ORIGEN. Escribe SI para seguir: " ok
[ "$ok" = "SI" ] || exit 1

docker compose stop moodle cron
docker compose up -d db
docker compose exec -T db psql -U moodle -d postgres -c "DROP DATABASE IF EXISTS moodle WITH (FORCE);" -c "CREATE DATABASE moodle OWNER moodle ENCODING 'UTF8';"
docker compose exec -T db pg_restore -U moodle -d moodle --no-owner < "$ORIGEN/moodle.dump"
docker compose run --rm --no-deps --entrypoint bash moodle -c \
    "rm -rf /var/www/moodledata/* && tar -C /var/www/moodledata -xzf - && chown -R www-data:www-data /var/www/moodledata" \
    < "$ORIGEN/moodledata.tar.gz"
docker compose up -d
echo "Restaurado. Revisa: docker compose logs -f moodle"
