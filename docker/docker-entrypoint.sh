#!/bin/sh

set -e

. /app/.venv/bin/activate

cd app
alembic upgrade head
cd ..

python3 /app/bot.py