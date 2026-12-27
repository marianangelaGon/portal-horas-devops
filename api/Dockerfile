FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Principio de mínimo privilegio: ejecutar sin permisos de root
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]