#!/usr/bin/env bash
set -euo pipefail

# Publishes the site (docs/) to https://openagent.mikahanninen.dev: static files
# under /var/www/openagent on mikahanninen.dev, served by the nginx site
# "openagent". The first run also writes the nginx site and requests the TLS
# certificate; later runs only sync files. *.mikahanninen.dev already resolves
# to the server, so there is no DNS step.

# Every site is tracked in Umami (stats.mikahanninen.dev); refuse to publish a page without the tag.
grep -q "stats.mikahanninen.dev/script.js" docs/index.html || { echo "docs/index.html has no Umami tracking tag" >&2; exit 1; }

# ── Config ────────────────────────────────────────────────────────────────────
SERVER="mikahanninen.dev"
REMOTE_USER="root"
REMOTE_DIR="/var/www/openagent"
SITE="openagent"
DOMAIN="openagent.mikahanninen.dev"
# ──────────────────────────────────────────────────────────────────────────────

echo "==> Syncing docs/ to $REMOTE_USER@$SERVER:$REMOTE_DIR"
rsync -av --delete \
  --exclude='.DS_Store' \
  --exclude='.thumbnail' \
  docs/ "$REMOTE_USER@$SERVER:$REMOTE_DIR/"

ssh "$REMOTE_USER@$SERVER" bash <<EOF2
set -euo pipefail

chown -R www-data:www-data "$REMOTE_DIR"

if [ ! -f /etc/nginx/sites-available/$SITE ]; then
  echo "==> Writing nginx site"
  cat > /etc/nginx/sites-available/$SITE <<NGINX
server {
    listen 80;
    server_name $DOMAIN;

    root $REMOTE_DIR;
    index index.html;

    gzip on;
    gzip_types text/plain text/css application/json application/javascript application/xml image/svg+xml;

    location /.well-known/acme-challenge/ { root /var/www/html; }

    location / {
        try_files \\\$uri \\\$uri/ =404;
    }
}
NGINX
  ln -sf /etc/nginx/sites-available/$SITE /etc/nginx/sites-enabled/$SITE
  nginx -t && systemctl reload nginx
fi

if [ ! -d /etc/letsencrypt/live/$DOMAIN ]; then
  echo "==> Requesting TLS certificate"
  certbot --nginx -d "$DOMAIN" --non-interactive --agree-tos --redirect
fi

echo "==> Checking the page"
curl -fsS -o /dev/null -w "HTTP %{http_code}, %{size_download} bytes\n" "https://$DOMAIN/"
echo "==> Live at https://$DOMAIN"
EOF2
