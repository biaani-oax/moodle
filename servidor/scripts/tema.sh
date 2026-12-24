#!/bin/bash
# Cambia el tema con el que abre Moodle:  ./scripts/tema.sh aurora | claro | violeta
# Los tres quedan siempre instalados; esto solo elige el inicial.
set -euo pipefail
cd "$(dirname "$0")/.."
case "${1:-}" in
    aurora|claro|violeta) ;;
    *) echo "Uso: ./scripts/tema.sh aurora | claro | violeta" >&2; exit 1 ;;
esac
docker compose exec -u www-data moodle php /opt/biaani/cli/configura.php "--tema=$1"
