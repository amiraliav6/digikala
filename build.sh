set -o errexit
pip install -r requirements.txt
python manage.py migrate
python manage.py create_superuser
python manage.py collectstatic --noinput