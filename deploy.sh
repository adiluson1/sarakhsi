#!/usr/bin/env bash
#
# Разворачивает на чистой Ubuntu весь стек: сайт, базу, nginx с HTTPS и
# почтовый сервер. Запускать от root:
#
#     sudo ./deploy.sh                 # домен берётся из .env, иначе sarakhsi.kg
#     sudo ./deploy.sh example.com     # явно задать домен при первом запуске
#
# Скрипт идемпотентен: повторный запуск обновляет то, что изменилось, и не
# трогает уже созданные пароли, сертификаты и данные.

set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO"

ENV_FILE="$REPO/.env"
SITE="docker compose -f docker-compose.yml -f docker-compose.prod.yml"
MAIL="docker compose --env-file $ENV_FILE -f mail/docker-compose.yml"

step() { printf '\n\033[1;32m==>\033[0m %s\n' "$1"; }
warn() { printf '\033[1;33m [!]\033[0m %s\n' "$1"; }
die()  { printf '\033[1;31m [x]\033[0m %s\n' "$1" >&2; exit 1; }

[ "$(id -u)" -eq 0 ] || die "нужны права root: sudo ./deploy.sh"

secret() { openssl rand -hex 24; }

# --------------------------------------------------------------- 1. .env

step "Настройки"

if [ -f "$ENV_FILE" ]; then
    echo "  .env уже есть, пароли и токены оставляю как есть"
else
    DOMAIN="${1:-sarakhsi.kg}"
    DB_PASS="$(secret)"
    cat > "$ENV_FILE" <<EOF
DOMAIN=$DOMAIN
ACME_EMAIL=info@$DOMAIN

POSTGRES_USER=sarakhsi
POSTGRES_PASSWORD=$DB_PASS
POSTGRES_DB=sarakhsi

DATABASE_URL=postgresql+psycopg://sarakhsi:$DB_PASS@db:5432/sarakhsi
ADMIN_TOKEN=$(secret)
CORS_ORIGINS=https://$DOMAIN,https://www.$DOMAIN

NUXT_PUBLIC_API_BASE=/api
NUXT_API_BASE_SERVER=http://backend:8000
NUXT_PUBLIC_SITE_URL=https://www.$DOMAIN

SMTP_HOST=
SMTP_PORT=465
SMTP_USER=noreply@$DOMAIN
SMTP_PASSWORD=
SMTP_STARTTLS=false
MAIL_FROM=noreply@$DOMAIN
MAIL_TO=

STALWART_RECOVERY_ADMIN=admin:$(secret)
NGINX_CONF=generated.conf
EOF
    chmod 600 "$ENV_FILE"
    echo "  создан .env со случайными паролями"
fi

set -a; . "$ENV_FILE"; set +a
[ -n "${DOMAIN:-}" ] || die "в .env не задан DOMAIN"
echo "  домен: $DOMAIN, почта: mail.$DOMAIN"

# ------------------------------------------------- 2. система и зависимости

step "Система"

if ! swapon --show | grep -q .; then
    # На 4 ГБ сборка фронтенда (npm run build берёт 2–4 ГБ) без swap
    # приводит к OOM, который убивает заодно и почтовый контейнер.
    fallocate -l 4G /swapfile
    chmod 600 /swapfile
    mkswap /swapfile >/dev/null
    swapon /swapfile
    grep -q '^/swapfile' /etc/fstab || echo '/swapfile none swap sw 0 0' >> /etc/fstab
    echo "  создан swap 4 ГБ"
else
    echo "  swap уже есть"
fi

if ! command -v docker >/dev/null 2>&1; then
    curl -fsSL https://get.docker.com | sh
    echo "  docker установлен"
else
    echo "  docker уже установлен"
fi
docker compose version >/dev/null 2>&1 || die "нужен docker compose v2"

if command -v ufw >/dev/null 2>&1; then
    for p in 22 80 443 25 465 587 143 993 4190; do ufw allow "$p"/tcp >/dev/null; done
    ufw --force enable >/dev/null
    echo "  порты открыты в ufw"
fi

docker network inspect sarakhsi-edge >/dev/null 2>&1 || docker network create sarakhsi-edge >/dev/null
mkdir -p nginx/certbot mail/etc mail/data

# Stalwart в контейнере работает не от root, а каталоги выше создаются от него.
# Без смены владельца сервер падает на первом же запуске: "Failed to open
# database: Permission denied" при попытке записи в /var/lib/stalwart.
MAIL_IMAGE="$($MAIL config --images 2>/dev/null | head -n1)"
if [ -n "$MAIL_IMAGE" ]; then
    MAIL_UID="$(docker run --rm --entrypoint id "$MAIL_IMAGE" -u 2>/dev/null || true)"
    MAIL_GID="$(docker run --rm --entrypoint id "$MAIL_IMAGE" -g 2>/dev/null || true)"
fi
# 2000 — пользователь stalwart в образе на момент написания; запасной вариант
# на случай, если образ ещё не скачан и определить UID не удалось.
chown -R "${MAIL_UID:-2000}:${MAIL_GID:-2000}" mail/etc mail/data
echo "  права на каталоги почты: ${MAIL_UID:-2000}:${MAIL_GID:-2000}"

# ------------------------------------------------------- 3. проверка порта 25

step "Проверка исходящего SMTP"
if timeout 8 bash -c 'cat < /dev/null > /dev/tcp/gmail-smtp-in.l.google.com/25' 2>/dev/null; then
    echo "  порт 25 открыт — почта сможет отправлять письма напрямую"
else
    warn "исходящий порт 25 закрыт. Принимать почту сервер сможет, отправлять — нет."
    warn "Напишите в поддержку хостинга с просьбой разблокировать исходящий SMTP."
    warn "Пока порт закрыт, настройте в Stalwart ретранслятор (relay host) на 587."
fi

# --------------------------------------------------------------- 4. сайт

render() {  # render <шаблон> — подставляет домен, не трогая переменные nginx
    sed "s|\${DOMAIN}|$DOMAIN|g" "nginx/templates/$1" > nginx/generated.conf
}

step "Сайт"
CERT_DIR="/etc/letsencrypt/live/$DOMAIN"
if [ -d "$CERT_DIR" ]; then render tls.conf.template; else render bootstrap.conf.template; fi

$SITE up -d --build
echo "  контейнеры подняты"

# Конфиг nginx примонтирован файлом, а не запечён в образ: docker compose не
# пересоздаёт контейнер, когда меняется только содержимое файла. Без явного
# reload сервер с уже выпущенным сертификатом продолжал бы работать со старым
# конфигом — новые location'ы не появлялись бы вовсе. Синтаксис проверяем
# заранее: reload с битым конфигом уронил бы работающий сайт.
if docker ps --format '{{.Names}}' | grep -qx sarakhsi-nginx; then
    if docker exec sarakhsi-nginx nginx -t >/dev/null 2>&1; then
        docker exec sarakhsi-nginx nginx -s reload
        echo "  конфиг nginx перечитан"
    else
        warn "конфиг nginx не проходит проверку, оставляю работать прежний:"
        docker exec sarakhsi-nginx nginx -t 2>&1 | sed 's/^/    /' || true
    fi
fi

# ---------------------------------------------------------------- 5. почта

step "Почтовый сервер"
$MAIL up -d
echo "  Stalwart запущен"

# ---------------------------------------------------------- 6. сертификат

step "Сертификат"
if [ -d "$CERT_DIR" ]; then
    echo "  сертификат уже выпущен, пропускаю"
else
    echo "  жду, пока nginx начнёт отвечать…"
    for _ in $(seq 1 60); do
        curl -fsS -o /dev/null "http://localhost/" && break || sleep 3
    done

    docker run --rm \
        -v /etc/letsencrypt:/etc/letsencrypt \
        -v "$REPO/nginx/certbot:/var/www/certbot" \
        certbot/certbot certonly --webroot -w /var/www/certbot \
        -d "$DOMAIN" -d "www.$DOMAIN" -d "mail.$DOMAIN" \
        --email "$ACME_EMAIL" --agree-tos --no-eff-email --non-interactive \
        || die "не удалось выпустить сертификат. Проверьте, что A-записи $DOMAIN, www и mail указывают на этот сервер."

    render tls.conf.template
    $SITE up -d nginx
    echo "  HTTPS включён"
fi

cat > /etc/cron.d/sarakhsi-certs <<EOF
# Продление сертификата. Почтовому серверу тоже нужно перечитать файлы.
0 4 * * 1 root docker run --rm -v /etc/letsencrypt:/etc/letsencrypt -v $REPO/nginx/certbot:/var/www/certbot certbot/certbot renew --quiet && docker exec sarakhsi-nginx nginx -s reload && docker restart sarakhsi-mail
EOF

# ---------------------------------------------------------------- 7. итог

IP="$(curl -4 -fsS --max-time 5 https://api.ipify.org 2>/dev/null || hostname -I | awk '{print $1}')"
ADMIN_PASS="${STALWART_RECOVERY_ADMIN#admin:}"
# Если в .env логин не задан, Stalwart печатает временный пароль в свой лог.
[ -n "$ADMIN_PASS" ] || ADMIN_PASS="см. $MAIL logs stalwart"

cat <<EOF

$(printf '\033[1;32m==> Готово\033[0m')

  Сайт      https://www.$DOMAIN
  Админка   https://www.$DOMAIN/admin      токен: $ADMIN_TOKEN
  Почта     https://mail.$DOMAIN           admin / $ADMIN_PASS

Осталось три ручных шага — без них почта работать не будет.

1. DNS у регистратора домена:

     A     @        $IP
     A     www      $IP
     A     mail     $IP
     MX    @        mail.$DOMAIN.        приоритет 10
     TXT   @        v=spf1 mx -all
     TXT   _dmarc   v=DMARC1; p=none; rua=mailto:info@$DOMAIN

2. Обратная запись (PTR) у хостинга: тикет с просьбой настроить
   rDNS для $IP на mail.$DOMAIN. Без неё письма будут отбиваться.

3. В админке почты https://mail.$DOMAIN:
     - добавить домен $DOMAIN;
     - сгенерировать ключ DKIM и добавить показанную TXT-запись в DNS;
     - в настройках TLS указать готовый сертификат:
         /etc/letsencrypt/live/$DOMAIN/fullchain.pem
         /etc/letsencrypt/live/$DOMAIN/privkey.pem
     - завести ящики info@$DOMAIN и noreply@$DOMAIN.

Затем впишите пароль ящика noreply@ в .env (SMTP_HOST=mail.$DOMAIN,
SMTP_PASSWORD=...) и выполните:

     sudo ./deploy.sh

Проверить доставляемость: отправьте письмо на адрес с https://www.mail-tester.com

EOF
