FROM python:alpine

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt -i https://pypi.mirrors.ustc.edu.cn/simple/ && \
    python manage.py collectstatic

ENV DJANGO_SETTINGS_MODULE api.settings
ENV DJANGO_DEBUG False
ENV DJANGO_DATABASES_ENGINE django.db.backends.postgresql
ENV DJANGO_DATABASES_NAME api
ENV DJANGO_DATABASES_USER postgres
ENV DJANGO_DATABASES_PASSWORD postgres
ENV DJANGO_DATABASES_HOST localhost
ENV DJANGO_DATABASES_PORT 5432

EXPOSE 8000

# VOLUME /app/static

CMD gunicorn api.asgi:application -k uvicorn.workers.UvicornWorker -b :8000
