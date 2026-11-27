#!/usr/bin/env bash
set -o errexit

# Always run from the Django project root, even if Render calls this script by path.
cd "$(dirname "$0")"

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput
