
# Use a specific, lightweight Python base image.
FROM python:3.12.16-slim-bookworm

# Prevent unnecessary Python bytecode and enable immediate logging.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install dependencies separately for better build caching.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create a dedicated non-root user.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid 10001 \
       --home-dir /app --no-create-home app

# Copy application files with correct ownership.
COPY --chown=10001:10001 . .

USER 10001:10001

EXPOSE 8000

# Start the Analytics API.
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
