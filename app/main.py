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

# Development-safe CORS: allow known local frontend origins
allowed_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-API-Key"],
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
