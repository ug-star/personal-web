FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /data/media /data/staticfiles

ENV DEBUG=False
ENV DATABASE_PATH=/data/db.sqlite3
ENV MEDIA_ROOT=/data/media
ENV STATIC_ROOT=/data/staticfiles
ENV SERVE_MEDIA=True
ENV ALLOWED_HOSTS=*

EXPOSE 8000

CMD ["sh", "deploy_start.sh"]
