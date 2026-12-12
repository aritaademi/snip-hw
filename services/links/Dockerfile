
# Use a specific, lightweight Python image.
FROM python:3.12.16-slim-bookworm

# Prevent Python from creating unnecessary .pyc files.
# Make Python logs appear immediately in Docker logs.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set the application directory.
WORKDIR /app

# Install dependencies first.
# This layer is reused when only application source code changes.
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root user with a fixed UID and GID.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid 10001 \
       --home-dir /app --no-create-home app

# Copy application source code and assign ownership to the app user.
COPY --chown=10001:10001 . .

# Run the service as a non-root user.
USER 10001:10001

# Document the internal application port.
EXPOSE 8000

# Start Uvicorn without development reload.
# Exec form allows the process to receive Docker stop signals.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
