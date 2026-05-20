from fastapi import FastAPI
from database.db import engine
from models.student import Student
from routes.students import router

Student.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Estudiantes",
    description="Examen Final - Gestión de Estudiantes",
    version="1.0.0"
)

app.include_router(router)