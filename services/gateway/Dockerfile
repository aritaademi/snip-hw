
# Lightweight, pinned Nginx image designed to run as non-root.
FROM nginxinc/nginx-unprivileged:1.27.5-alpine

# Configure internal service addresses.
ENV DNS_RESOLVER=127.0.0.11 \
    WEB_UPSTREAM=web:80 \
    LINKS_UPSTREAM=links:8000 \
    REDIRECT_UPSTREAM=redirect:8000 \
    ANALYTICS_UPSTREAM=analytics:8000

# Nginx automatically processes templates using envsubst.
COPY templates /etc/nginx/templates

EXPOSE 8080
