import os

from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from database.database import init_schema, validate_database_config
from app.routes import (
    auth,
    integrations,
    lookups,
    presentations,
    research,
    research_evaluations,
    research_outputs,
    users,
)

# Create tables only when explicitly enabled for local/dev convenience.
validate_database_config()
db_auto_create = os.getenv("DB_AUTO_CREATE", "false").strip().lower() in {"1", "true", "yes", "on"}
if db_auto_create:
    init_schema("database/schema.sql")

# Initialize FastAPI app
app = FastAPI(
    title="Scholar Sphere API",
    description="ScholarSphere backend API with JWT auth, role management, and research data services",
    version="2.0.0"
)


app = FastAPI(
    title="Scholar Sphere API",
    version="2.0.0",
    description="ScholarSphere backend API with public endpoints for all features.",
    openapi_tags=[
        {"name": "Users", "description": "User management endpoints."},
        {"name": "Research", "description": "Research data endpoints."},
        {"name": "Lookups", "description": "Lookup tables and reference data."},
    ],
    # Remove all security schemes from OpenAPI
    docs_url="/docs",
    redoc_url=None,
    openapi_url="/openapi.json"
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(research.router)
app.include_router(research_evaluations.router)
app.include_router(research_outputs.router)
app.include_router(lookups.router)
app.include_router(presentations.router)
app.include_router(integrations.router)


@app.get("/")
def root():
    return {"status": "healthy", "message": "API is running"}


@app.get("/health")
def health():
    return {"status": "healthy", "message": "API is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
