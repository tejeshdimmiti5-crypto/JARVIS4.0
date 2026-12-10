#!/bin/sh
set -eu

if [ "${ENVIRONMENT:-development}" = "production" ]; then
  : "${JWT_SECRET:?JWT_SECRET must be set in production}"
  if [ "${#JWT_SECRET}" -lt 32 ]; then
    echo "JWT_SECRET must be at least 32 characters in production" >&2
    exit 1
  fi
fi

echo "JARVIS: applying database migrations..."
APP_DATABASE_URL="${DATABASE_URL:-}"
if [ -n "${DATABASE_URL_UNPOOLED:-}" ]; then
  export DATABASE_URL="$DATABASE_URL_UNPOOLED"
fi
alembic upgrade head
if [ -n "$APP_DATABASE_URL" ]; then
  export DATABASE_URL="$APP_DATABASE_URL"
fi

exec "$@"
