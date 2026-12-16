#!/bin/bash
# Respaldo: volcado de PostgreSQL + moodledata (archivos subidos). Guarda en servidor/respaldos/<fecha>/
# y borra los de más de RETENER_DIAS (14 por omisión). Restaura con scripts/restaurar.sh.
set -euo pipefail
cd "$(dirname "$0")/.."
DESTINO="${RESPALDOS:-$(pwd)/respaldos}/$(date +%F_%H%M)"
mkdir -p "$DESTINO"

docker compose exec -T moodle php admin/cli/maintenance.php --enable >/dev/null || true
trap 'docker compose exec -T moodle php admin/cli/maintenance.php --disable >/dev/null || true' EXIT

docker compose exec -T db pg_dump -U moodle -d moodle -Fc > "$DESTINO/moodle.dump"
docker compose exec -T moodle tar -C /var/www/moodledata --exclude=./cache --exclude=./localcache \
    --exclude=./sessions --exclude=./temp --exclude=./trashdir -czf - . > "$DESTINO/moodledata.tar.gz"
cp .env "$DESTINO/env.copia"; chmod 600 "$DESTINO/env.copia"

find "$(dirname "$DESTINO")" -mindepth 1 -maxdepth 1 -type d -mtime +"${RETENER_DIAS:-14}" -exec rm -rf {} +
echo "Respaldo en $DESTINO ($(du -sh "$DESTINO" | cut -f1))"
echo "Cópialo fuera del servidor (Nextcloud, disco externo o rclone) para que sirva de verdad."
