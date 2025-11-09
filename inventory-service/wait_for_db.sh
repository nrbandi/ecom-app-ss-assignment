#!/bin/sh

set -e

echo "⏳ Waiting for PostgreSQL at $POSTGRES_HOST:$POSTGRES_PORT..."
until nc -z $POSTGRES_HOST $POSTGRES_PORT; do
  sleep 1
done

echo "✅ PostgreSQL is available! Running migrations..."
python manage.py migrate

echo "🚀 Starting Gunicorn server..."
exec gunicorn --bind 0.0.0.0:8000 inventory_service.wsgi:application