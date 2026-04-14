#! /usr/bin/env sh
set -e

pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements/dev.txt

python manage.py makemigrations
python manage.py migrate

python manage.py runserver