import os
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .config import settings
from .database import create_db_and_tables
from .routers.endpoints import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """FastAPI lifespan context manager to handle startup and shutdown events."""
    print("Application startup: Creating database tables...")
    create_db_and_tables()
    print("Database tables created.")
    yield
    print("Application shutdown.")


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="0.1.0",
    description="FastAPI backend for the trail project",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[str(origin) for origin in settings.CORS_ORIGINS], # Allows specific origins
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods
    allow_headers=["*"], # Allows all headers
)

# Include API routers
app.include_router(api_router)


@app.get("/", tags=["Root"]):
async def read_root():
    """Root endpoint for the API.""":
    return {"message": "Welcome to the Trail API! Visit /docs for API documentation."}

:
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
