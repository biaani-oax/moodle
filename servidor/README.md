# Servidor Moodle de Biaani

Todo lo necesario para levantar Moodle en el servidor Ubuntu (rtxa400) de forma reproducible:
si el servidor se reinstala, se repiten los mismos 4 pasos y queda igual.

```
servidor/
  docker-compose.yml     PostgreSQL 17 + Redis + Moodle (Apache/PHP 8.3) + cron; opcionales: Caddy, Jobe, Maxima
  .env.example           variables (URL, contraseñas, idioma); se copia a .env, que no se sube a git
  moodle/                imagen de Moodle: Dockerfile, config.php, Apache, PHP, fuentes, scripts CLI
    cli/configura.php    idioma es_mx, zona horaria, tema y logos de la marca
    cli/tema/            SCSS de Aurora (oscuro) e Iris + Lavanda (claro), sobre Boost
    tema-violeta/        tema "Biaani Violeta", hijo de Boost: reusa las reglas de Aurora con otra paleta
    plugins.txt          plugins que se hornean en la imagen (STACK, CodeRunner…)
  caddy/Caddyfile        HTTPS automático si hay dominio propio
  scripts/               preparar-ubuntu, instalar, respaldar, restaurar, actualizar, configurar, tema
```

## Decisiones

| Tema | Tres instalados: **aurora** (inicial), **claro** y **violeta** | Se elige con `scripts/tema.sh`. Aurora y claro son los dos modos de Boost, y cada persona puede alternarlos en la barra superior; violeta tiene un solo modo. Usan el modo oscuro nativo de Moodle 5.3, que Moodle todavía marca como experimental. |
|---|---|---|
| Versión | **Moodle 5.3 LTS** (`v5.3.2`) | Soporte de seguridad hasta octubre de 2029. Pide PHP ≥ 8.3, PostgreSQL ≥ 17, `sodium` y `max_input_vars ≥ 5000`. |
| Forma | **Docker Compose** | Ubuntu 24.04 trae PostgreSQL 16 y Moodle 5.3 pide 17; en contenedores no se toca el PostgreSQL ni el bot de WhatsApp que ya viven en el servidor. Reinstalar = `git clone` + `.env` + un comando. |
| Base de datos | PostgreSQL 17 propio, sin puerto expuesto | No choca con el PostgreSQL del bot en el 5432. |
| Raíz web | `public/` | Desde Moodle 5.1 el código del servidor queda fuera del alcance web. Apache manda las rutas a `r.php` (router configurado). |
| Acceso | `127.0.0.1:8080` | Nada queda abierto a internet hasta que elijas cómo publicarlo (ver abajo). |
| Marca | Submódulo `marca/` → `biaani-oax/biaani` | Los logos salen de `kit-marca/logo/` y `configura.php` los recolorea a la paleta nueva. Las fuentes Jost y JetBrains Mono (OFL) van dentro de la imagen, sin Google Fonts. |
| Tema | Tres instalados: **aurora** (inicial), **claro** y **violeta** | Se elige con `scripts/tema.sh`. Aurora y claro son los dos modos de Boost, y cada persona puede alternarlos en la barra superior; violeta tiene un solo modo. Usan el modo oscuro nativo de Moodle 5.3, que Moodle todavía marca como experimental. |

## Pasos después de reinstalar Ubuntu 24.04

1. **Clonar** (con el submódulo de la marca; es privado, así que el servidor necesita acceso a GitHub con tu cuenta, por ejemplo `gh auth login`):
   ```bash
   git clone --recurse-submodules https://github.com/biaani-oax/moodle.git ~/moodle
   ```
2. **Preparar el sistema** (Docker, firewall, actualizaciones de seguridad, respaldo diario a las 3:15):
   ```bash
   sudo bash ~/moodle/servidor/scripts/preparar-ubuntu.sh
   # con dominio propio y Caddy: sudo ABRIR_WEB=1 bash ...
   ```
   Cierra y abre la sesión SSH para poder usar `docker` sin `sudo`.
3. **Configurar**:
   ```bash
   cd ~/moodle/servidor && cp .env.example .env && nano .env
   ```
   Lo mínimo: `MOODLE_URL`, `MOODLE_DB_PASSWORD`, `MOODLE_ADMIN_PASSWORD`, `MOODLE_ADMIN_EMAIL`. Genera contraseñas con `openssl rand -base64 24`.
   **Decide `MOODLE_URL` antes de instalar**: cambiarla después se puede, pero hay que reescribir enlaces.
4. **Instalar**:
   ```bash
   ./scripts/instalar.sh
   ```
   La primera vez construye la imagen (unos minutos), instala la base (3 a 6 min) y aplica la configuración de Biaani. Cuando el log diga `Installation completed successfully` y `[biaani] Listo`, entra con el usuario admin.

## Cómo publicarlo

Elige una. Las tres conviven con el bot de WhatsApp.

- **Solo en tu red o tu tailnet** (para probar): `MOODLE_BIND=0.0.0.0`, `MOODLE_URL=http://<ip-del-servidor>:8080` y abre el puerto solo a la red local (`sudo ufw allow from 192.168.0.0/16 to any port 8080`).
- **Tailscale Funnel** (sin dominio, sin abrir puertos). El bot ya usa Funnel en el 443, así que Moodle va en el **8443**:
  ```bash
  sudo tailscale funnel --bg --https=8443 http://127.0.0.1:8080
  ```
  En `.env`: `MOODLE_URL=https://<maquina>.<tailnet>.ts.net:8443` y `MOODLE_SSLPROXY=1`.
- **Dominio propio** (p. ej. `moodle.biaani.mx`) con un registro A a la IP pública y los puertos 80/443 abiertos en el router:
  `MOODLE_DOMINIO=moodle.biaani.mx`, `MOODLE_URL=https://moodle.biaani.mx`, `MOODLE_SSLPROXY=1`, y
  `./scripts/instalar.sh --profile caddy`. Caddy saca el certificado de Let's Encrypt solo.

## Día a día

| Tarea | Comando (desde `servidor/`) |
|---|---|
| Ver el estado | `docker compose ps` |
| Ver errores | `docker compose logs -f moodle` (o `cron`) |
| Respaldar ahora | `./scripts/respaldar.sh` → `respaldos/<fecha>/` (cópialo fuera del servidor) |
| Restaurar | `./scripts/restaurar.sh respaldos/<fecha>` |
| Actualizar Moodle | cambia `MOODLE_REF` en `.env` (p. ej. `v5.3.3`) y `./scripts/actualizar.sh` |
| Reaplicar la marca | `git -C .. submodule update --remote marca && ./scripts/configurar.sh` |
| Cambiar el tema inicial | `./scripts/tema.sh aurora` (o `claro`, o `violeta`) |
| Aplicar cambios de los temas (`cli/tema/`, `tema-violeta/`, fuentes) | `git -C .. pull && docker compose up -d --build`, esperar a que esté `healthy` y `./scripts/configurar.sh` |
| Comando de Moodle | `docker compose exec -u www-data moodle php admin/cli/<script>.php` |

## Autoevaluación sin IA (siguiente fase)

Para que Moodle califique solo, con motores deterministas:

- **Matemáticas y física: STACK** (álgebra computacional con Maxima). Acepta respuestas equivalentes (`1/2` = `0.5` = `2/4`) y da retroalimentación según el error. Activa el servicio con `--profile stack` y descomenta las líneas de STACK en `moodle/plugins.txt`.
- **Programación: CodeRunner** + **Jobe** (sandbox que ejecuta el código del alumno contra casos de prueba, como en un concurso). `--profile coderunner` y descomenta CodeRunner en `plugins.txt`.

Antes de activarlos hay que confirmar qué rama de cada plugin es compatible con Moodle 5.3; por eso vienen comentados.
El puente con las guías LaTeX (`\respuesta{}`, `\verifica{}` y `extraer_respuestas.py`) es exportar cada problema a XML de Moodle o a STACK; eso va en otra tarea.

## Qué está probado

- Instalación completa de Moodle 5.3.2 con este `config.php` sobre PHP 8.3 (Ubuntu 24.04) y PostgreSQL 17, y `cli/configura.php` aplicando los temas y los logos (los tres temas se probaron con PostgreSQL 16): acceso, tablero, curso, lección, tarea, cuestionario, calendario y perfil, en los tres temas, con el texto a 4.5:1 de contraste o más.
- **Falta probar** la construcción de la imagen Docker de punta a punta (el entorno donde se preparó no tenía acceso a los repositorios de Debian) y la descarga del paquete de idioma `es_mx`, que necesita salida a `download.moodle.org`. Si falla, `configura.php` lo avisa y Moodle queda en inglés; se reintenta con `./scripts/configurar.sh`.
