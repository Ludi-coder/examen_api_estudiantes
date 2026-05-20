from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timezone
from pydantic import BaseModel
from typing import Optional, List
from database.db import get_db
from models.student import Student

router = APIRouter()

class StudentCreate(BaseModel):
    dni:         str
    name:        str
    age:         int
    grade:       float
    is_approved: bool

class StudentUpdate(BaseModel):
    dni:         Optional[str]   = None
    name:        Optional[str]   = None
    age:         Optional[int]   = None
    grade:       Optional[float] = None
    is_approved: Optional[bool]  = None

@router.post("/students", status_code=201)
def create_student(data: StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(Student).filter(Student.dni == data.dni).first()
    if existing:
        raise HTTPException(status_code=400, detail="DNI ya registrado")
    student = Student(**data.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@router.get("/students")
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()

@router.get("/students/average")
def get_average(db: Session = Depends(get_db)):
    result = db.query(func.avg(Student.grade)).scalar()
    if result is None:
        raise HTTPException(status_code=404, detail="No hay estudiantes")
    return {"average_grade": round(result, 2)}

@router.get("/students/table", response_class=HTMLResponse)
def get_table(db: Session = Depends(get_db)):
    students = db.query(Student).all()
    rows = ""
    for s in students:
        rows += f"""
        <tr>
            <td>{s.id}</td>
            <td>{s.dni}</td>
            <td>{s.name}</td>
            <td>{s.age}</td>
            <td>{s.grade}</td>
            <td>{"✅" if s.is_approved else "❌"}</td>
        </tr>"""
    html = f"""
    <table border='1'>
        <thead>
            <tr>
                <th>ID</th><th>DNI</th><th>Nombre</th>
                <th>Edad</th><th>Nota</th><th>Aprobado</th>
            </tr>
        </thead>
        <tbody>{rows}</tbody>
    </table>"""
    return HTMLResponse(content=html)

@router.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return student

@router.patch("/students/{id}")
def update_student(id: int, data: StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(student, field, value)
    student.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(student)
    return student

@router.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    db.delete(student)
    db.commit()
    return {"message": f"Estudiante {id} eliminado"}

@router.post("/students/bulk", status_code=201)
def bulk_create(students: List[StudentCreate], db: Session = Depends(get_db)):
    created = []
    for data in students:
        existing = db.query(Student).filter(Student.dni == data.dni).first()
        if existing:
            raise HTTPException(status_code=400, detail=f"DNI {data.dni} ya existe")
        student = Student(**data.model_dump())
        db.add(student)
        created.append(student)
    db.commit()
    return {"created": len(created), "message": "Estudiantes creados exitosamente"}