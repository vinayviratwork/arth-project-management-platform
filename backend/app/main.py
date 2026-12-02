"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings

app = FastAPI(
    title="Project Management Platform",
    description="A production-quality project management API with PBAC authorization.",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS — origins configured via CORS_ALLOWED_ORIGINS env variable
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.CORS_ALLOWED_ORIGINS.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
async def health_check() -> JSONResponse:
    """Health check endpoint. Returns service status. No authentication required."""
    return JSONResponse(
        status_code=200,
        content={"success": True, "message": "Service is healthy", "data": {"status": "ok"}},
    )
