#!/bin/bash
set -e

echo "Waiting for PostgreSQL..."
while ! nc -z $POSTGRES_HOST $POSTGRES_PORT; do
    sleep 1
done
echo "PostgreSQL ready."

echo "Waiting for Redis..."
while ! nc -z redis 6379; do
    sleep 1
done
echo "Redis ready."

echo "Running migrations..."
python django_app/manage.py migrate --noinput

echo "Collecting static files..."
python django_app/manage.py collectstatic --noinput

exec "$@"
