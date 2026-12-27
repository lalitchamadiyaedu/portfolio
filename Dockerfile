FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home studio
COPY . .
RUN mkdir -p uploads staticfiles && chown studio:studio uploads staticfiles
USER studio
RUN DEBUG=1 python manage.py collectstatic --noinput
EXPOSE 8000
CMD ["sh","-c","python manage.py migrate && exec gunicorn config.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2"]
