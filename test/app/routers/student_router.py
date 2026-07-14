from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import app.services.student_services as student_services
from app.schemas.student_schema import StudentCreateDTO
student_router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

# Viết API bên trong router

@student_router.get("/")
def get_all_student (db: Session = Depends(get_db)):
    db_student = student_services.get_all_student(db)
    return {
        "message": "Lấy thành công",
        "data": db_student
    }

@student_router.post("/")
def add_student (student: StudentCreateDTO, db: Session = Depends(get_db)):
    db_student = student_services.add_student(db, student)

    return {
        "message": "Thêm thành công",
        "data": db_student
    }
