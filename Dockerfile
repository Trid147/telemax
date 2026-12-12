FROM mcr.microsoft.com/playwright/python:v1.66.0-noble

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN pip install -r requirements.txt --no-cache-dir

COPY main.py .
COPY src/ ./src/

RUN mkdir -p /app/max_session && chown -R pwuser:pwuser /app/max_session
USER pwuser

CMD ["python", "main.py"]