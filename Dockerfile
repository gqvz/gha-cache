# syntax=docker/dockerfile:1.4

# Base image with Python
FROM python:3.12-slim as base

WORKDIR /app

# Install dependencies in a separate layer for better caching
FROM base as deps

# Copy only requirements first to leverage Docker layer caching
COPY requirements.txt .

# Install dependencies - this layer gets cached if requirements.txt doesn't change
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir -r requirements.txt

# Development/test image
FROM deps as test

# Copy source code
COPY src/ ./src/
COPY tests/ ./tests/
COPY pytest.ini .

# Run tests
CMD ["pytest", "-v", "--tb=short"]

# Production image
FROM deps as production

# Copy only the source code needed for production
COPY src/ ./src/

# Create non-root user
RUN useradd --create-home --shell /bin/bash appuser
USER appuser

EXPOSE 8000

CMD ["python", "-m", "src.main"]
