from fastapi import FastAPI, Depends
from database import Base, engine, get_db
from app.models.student_model import ModelStudent, ProfileModel
from sqlalchemy.orm import Session
from app.routers.student_router import student_router

app = FastAPI(docs_url="/")

Base.metadata.create_all(bind=engine)

app.include_router(student_router)

@app.get("/test")

def get_test(db: Session = Depends(get_db)):
    return {"Kết nối thành công"}


# yêu cầu 1: Tạo bảng Department