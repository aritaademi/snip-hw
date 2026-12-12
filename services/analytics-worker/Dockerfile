
FROM python:3.12.16-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies first for better caching.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create a dedicated non-root user.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid 10001 \
       --home-dir /app --no-create-home app

# Copy worker source code.
COPY --chown=10001:10001 . .

USER 10001:10001

EXPOSE 8001

# Start the background worker.
CMD ["python", "-m", "app.main"]
