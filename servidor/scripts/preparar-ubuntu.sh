#!/bin/bash
# Prepara un Ubuntu Server 24.04 recién instalado para correr el Moodle de Biaani.
# Correr UNA vez, como usuario con sudo:   sudo bash servidor/scripts/preparar-ubuntu.sh
# Es idempotente: si se vuelve a correr no rompe nada.
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Córrelo con sudo"; exit 1; }
. /etc/os-release
[ "${VERSION_ID}" = "24.04" ] || echo "Aviso: probado para Ubuntu 24.04 y este es ${PRETTY_NAME}"
USUARIO="${SUDO_USER:-$(logname 2>/dev/null || echo root)}"

echo "== Paquetes base y actualizaciones automáticas de seguridad"
apt-get update
apt-get install -y ca-certificates curl git gnupg ufw unattended-upgrades fail2ban
dpkg-reconfigure -f noninteractive unattended-upgrades
timedatectl set-timezone America/Mexico_City || true

echo "== Docker Engine + plugin compose (repositorio oficial de Docker)"
if ! command -v docker >/dev/null; then
    install -m 0755 -d /etc/apt/keyrings
    curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
    chmod a+r /etc/apt/keyrings/docker.asc
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu ${VERSION_CODENAME} stable" \
        > /etc/apt/sources.list.d/docker.list
    apt-get update
    apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
fi
systemctl enable --now docker
if [ "$USUARIO" != "root" ]; then
    usermod -aG docker "$USUARIO"
    echo "   $USUARIO quedó en el grupo docker (cierra y abre la sesión SSH para que aplique)"
fi

echo "== Firewall: SSH siempre abierto; 80/443 solo si vas a usar dominio propio con Caddy"
ufw allow OpenSSH
if [ "${ABRIR_WEB:-0}" = "1" ]; then
    ufw allow 80/tcp
    ufw allow 443/tcp
fi
ufw --force enable
ufw status verbose

echo "== Respaldo diario (03:15) con servidor/scripts/respaldar.sh"
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
cat > /etc/cron.d/biaani-moodle-respaldo <<CRON
15 3 * * * root cd ${REPO}/servidor && ./scripts/respaldar.sh >> /var/log/biaani-moodle-respaldo.log 2>&1
CRON

echo
echo "Listo. Siguiente paso (sin sudo):"
echo "  cd ${REPO}/servidor && cp .env.example .env && nano .env"
echo "  ./scripts/instalar.sh"
