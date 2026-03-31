
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import campus, college, department, role

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://firmamental-unicameral-kane.ngrok-free.dev"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(campus.router)
app.include_router(college.router)
app.include_router(department.router)
app.include_router(role.router)
