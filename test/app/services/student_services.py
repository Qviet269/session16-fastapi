from sqlalchemy.orm import Session
from app.models.student_model import ModelStudent
from app.schemas.student_schema import StudentCreateDTO
from sqlalchemy.exc import  SQLAlchemyError

def get_all_student(db: Session):
    return db.query(ModelStudent).all()

def add_student(db: Session, student: StudentCreateDTO):
    try:
        new_student = ModelStudent(
            name = student.name,
            age = student.age
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student
    except SQLAlchemyError as s:
        db.rollback()
        raise s