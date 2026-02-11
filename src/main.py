"""Main application module."""

import structlog
from fastapi import FastAPI
from pydantic import BaseModel

log = structlog.get_logger()

app = FastAPI(title="GHA Cache Test App", version="0.1.0")


class HealthResponse(BaseModel):
    status: str
    version: str


@app.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Health check endpoint."""
    log.info("health_check_called")
    return HealthResponse(status="healthy", version="0.1.0")


@app.get("/")
async def root() -> dict:
    """Root endpoint."""
    return {"message": "Hello from GHA Cache Test App!"}


def main() -> None:
    """Run the application."""
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)



if __name__ == "__main__":
    main()
