# GHA Cache Test

A simple Python app to test GitHub Actions Docker layer caching.

## How it works

### Push to main (`build.yml`)
- Builds Docker images for both `test` and `production` targets
- Stores all layers to GitHub Actions cache using `cache-to: type=gha,mode=max`

### Pull Requests (`pr.yml`)
- Uses cached layers from GHA cache with `cache-from: type=gha`
- Runs tests, linting, and production build verification
- Much faster builds when cache is warm

## Local Development

```bash
# Build test image
docker build --target test -t gha-cache-test:test .

# Run tests
docker run --rm gha-cache-test:test

# Build and run production
docker build --target production -t gha-cache-test:latest .
docker run -p 8000:8000 gha-cache-test:latest
```

## Project Structure

```
.
├── .github/workflows/
│   ├── build.yml      # Push to main - builds and caches
│   └── pr.yml         # PRs - uses cache, runs tests
├── src/
│   ├── __init__.py
│   ├── main.py        # FastAPI app
│   └── utils.py       # Utility functions
├── tests/
│   ├── test_main.py
│   └── test_utils.py
├── Dockerfile         # Multi-stage build
├── requirements.txt   # Many packages for cache testing
└── pytest.ini
```
