# Imagen de Moodle para Biaani: PHP 8.3 + Apache, código de Moodle horneado en la imagen.
# Moodle 5.3 (LTS) pide PHP >= 8.3, la extensión sodium y max_input_vars >= 5000.
# Desde Moodle 5.1 la raíz web es la carpeta public/ y las herramientas CLI siguen en admin/cli/.
ARG BASE_IMAGE=php:8.3-apache
FROM ${BASE_IMAGE}

ARG MOODLE_REF=v5.3.2

# Dependencias del sistema: extensiones de PHP, ghostscript (anotar PDF),
# graphviz/poppler (conversiones), git (descargar Moodle y plugins).
RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends \
        git unzip ghostscript poppler-utils graphviz cron \
        libpq-dev libicu-dev libzip-dev libpng-dev libjpeg62-turbo-dev libfreetype6-dev \
        libxml2-dev libsodium-dev libxslt1-dev; \
    docker-php-ext-configure gd --with-freetype --with-jpeg; \
    docker-php-ext-install -j"$(nproc)" pgsql intl zip gd soap exif opcache xsl; \
    pecl install redis; docker-php-ext-enable redis; \
    rm -rf /var/lib/apt/lists/* /tmp/pear; \
    php -m | grep -qi sodium

# Código de Moodle (una sola etiqueta, sin historial)
RUN git clone --depth 1 --branch "${MOODLE_REF}" https://github.com/moodle/moodle.git /var/www/moodle \
    && rm -rf /var/www/moodle/.git

# Plugins opcionales (lista en plugins.txt: "ruta-destino url-git rama")
COPY plugins.txt /tmp/plugins.txt
RUN set -eux; \
    grep -vE '^\s*(#|$)' /tmp/plugins.txt | while read -r destino url rama; do \
        git clone --depth 1 --branch "$rama" "$url" "/var/www/moodle/$destino"; \
        rm -rf "/var/www/moodle/$destino/.git"; \
    done

COPY php-moodle.ini /usr/local/etc/php/conf.d/zz-moodle.ini
COPY apache-moodle.conf /etc/apache2/sites-available/000-default.conf
COPY config.php /var/www/moodle/config.php
COPY cli/ /opt/biaani/cli/
# Tipografías de la marca (licencia OFL), servidas como archivos estáticos
COPY fuentes/ /var/www/moodle/public/biaani/fuentes/
# Tema violeta (hijo de Boost)
COPY tema-violeta/ /var/www/moodle/public/theme/biaanivioleta/
COPY entrypoint.sh /usr/local/bin/biaani-entrypoint
RUN set -eux; \
    a2enmod rewrite headers remoteip expires; \
    chmod +x /usr/local/bin/biaani-entrypoint; \
    mkdir -p /var/www/moodledata; \
    chown -R root:root /var/www/moodle; \
    chown www-data:www-data /var/www/moodledata

WORKDIR /var/www/moodle
VOLUME ["/var/www/moodledata"]
ENTRYPOINT ["biaani-entrypoint"]
CMD ["apache2-foreground"]
