from database import Base
from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship


class ModelStudent(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)

    # liên kết theo chiều xuôi
    profile = relationship("ProfileModel", back_populates="student", uselist=False)

# Tạo thêm bảng profile

class ProfileModel(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    bio = Column(String(100), nullable=False)

    # Viết khóa ngoại
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)

    # liên kết thieu chiều ngược
    student = relationship("ModelStudent", back_populates="profile")
# Mối quan hệ 1-1
