
FROM python:3.12.16-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install only the application's pinned dependencies.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create a dedicated non-root group and user.
RUN groupadd --system --gid 10001 app \
    && useradd --system --uid 10001 --gid 10001 \
       --home-dir /app --no-create-home app

# Copy the cleanup application.
COPY --chown=10001:10001 . .

USER 10001:10001

# This is a one-shot job, so no network port is exposed.
CMD ["python", "-m", "app.main"]
