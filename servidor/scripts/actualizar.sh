#!/bin/bash
# Actualiza Moodle: cambia MOODLE_REF en .env (p. ej. v5.3.3), y corre este script.
# Hace un respaldo, reconstruye la imagen y el contenedor aplica upgrade.php al arrancar.
set -euo pipefail
cd "$(dirname "$0")/.."
git -C .. pull --ff-only || echo "Aviso: no pude hacer git pull; sigo con lo que hay"
git -C .. submodule update --init --recursive marca 2>/dev/null || true
./scripts/respaldar.sh
docker compose build --pull
docker compose up -d
docker compose logs -f moodle
