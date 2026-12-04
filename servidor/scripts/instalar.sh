#!/bin/bash
# Construye la imagen y levanta Moodle. La primera vez instala la base de datos (tarda 3-6 min).
#   cd servidor && ./scripts/instalar.sh [--profile caddy] [--profile coderunner] [--profile stack]
set -euo pipefail
cd "$(dirname "$0")/.."

[ -f .env ] || { echo "Falta servidor/.env: cp .env.example .env y edítalo"; exit 1; }
if grep -qE '^(MOODLE_DB_PASSWORD|MOODLE_ADMIN_PASSWORD)=cambia-esto' .env; then
    echo "Cambia las contraseñas de ejemplo en .env (openssl rand -base64 24)"; exit 1
fi
# El kit de marca (submódulo) es opcional: sin él Moodle funciona, solo sin logos.
git -C .. submodule update --init --recursive marca 2>/dev/null \
    || echo "Aviso: no pude bajar el submódulo marca/ (repo privado). Se instala sin logos."
mkdir -p ../marca/kit-marca/logo

docker compose "$@" build
docker compose "$@" up -d
echo "Siguiendo el arranque (Ctrl+C para salir; Moodle sigue corriendo):"
docker compose logs -f moodle
