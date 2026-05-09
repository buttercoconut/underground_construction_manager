"""Main entry point for the FastAPI backend.

This file sets up the FastAPI application, includes routers, and configures
database connections. It follows the recommended structure for a small
micro‑service.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers
from .api.routers.project import router as project_router
from .api.routers.task import router as task_router
from .api.routers.material import router as material_router
from .api.routers.safety_check import router as safety_router
from .api.routers.user import router as user_router

# Database initialization
from .database.database import engine, Base

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Underground Construction Manager API")

# Allow CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vue dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(project_router, prefix="/projects", tags=["projects"])
app.include_router(task_router, prefix="/tasks", tags=["tasks"])
app.include_router(material_router, prefix="/materials", tags=["materials"])
app.include_router(safety_router, prefix="/safety", tags=["safety"])
app.include_router(user_router, prefix="/users", tags=["users"])

@app.get("/health")
async def health_check():
    return {"status": "ok"}
