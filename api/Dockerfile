FROM python:3.10-slim

WORKDIR /app

# copy requirements first (better caching)
COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# copy application code
COPY app/ app/

# security: non-root user
RUN useradd -m appuser && chown -R appuser /app
USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
