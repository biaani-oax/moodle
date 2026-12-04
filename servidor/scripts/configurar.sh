#!/bin/bash
# Vuelve a aplicar la configuración de Biaani (idioma, zona horaria, colores, tipografía y logos).
# Útil después de actualizar el kit de marca: git submodule update --remote marca && ./scripts/configurar.sh
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose exec -u www-data moodle php /opt/biaani/cli/configura.php
