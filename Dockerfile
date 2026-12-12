FROM mcr.microsoft.com/playwright/python:v1.66.0-noble

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN pip install -r requirements.txt --no-cache-dir

COPY main.py .
COPY src/ ./src/

RUN useradd -m -u 1001 appuser && chown -R appuser:appuser /app
USER appuser

CMD ["python", "main.py"]