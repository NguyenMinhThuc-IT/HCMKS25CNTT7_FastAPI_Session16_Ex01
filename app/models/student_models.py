# app/models/student_models.py
from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

# 1. Bảng trung gian Nhiều - Nhiều (Student <-> Course)
student_course = Table(
    "student_course", 
    Base.metadata,
    Column("student_id", Integer, ForeignKey("students.id", ondelete="CASCADE"), primary_key=True),
    Column("course_id", Integer, ForeignKey("courses.id", ondelete="CASCADE"), primary_key=True)
)

# 2. Khai báo các lớp bảng (Models)
class Department(Base):
    """Bảng Khoa (Quan hệ 1 - N với Student)"""
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    # Kết nối ngược về Student (Đồng bộ qua biến 'department' ở lớp Student)
    students = relationship("Student", back_populates="department")


class Student(Base):
    """Bảng Sinh Viên (Trung tâm kết nối các mối quan hệ)"""
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    
    # Quan hệ 1 - N với Department
    department_id = Column(Integer, ForeignKey("departments.id", ondelete="SET NULL"), nullable=True)
    department = relationship("Department", back_populates="students")
    
    # Quan hệ 1 - 1 với Profile (uselist=False đảm bảo chỉ có 1 đối tượng duy nhất)
    profile = relationship("Profile", back_populates="student", uselist=False)
    
    # Quan hệ N - N với Course (Đi qua bảng trung gian student_course)
    courses = relationship("Course", secondary=student_course, back_populates="students")


class Profile(Base):
    """Bảng Hồ sơ bảo mật (Quan hệ 1 - 1 với Student)"""
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255), nullable=True)
    
    # unique=True đảm bảo 1 sinh viên vật lý không thể có 2 dòng hồ sơ ở DB
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), unique=True, nullable=False)
    student = relationship("Student", back_populates="profile")


class Course(Base):
    """Bảng Môn học (Quan hệ N - N với Student)"""
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    # Quan hệ N - N với Student (Đi qua bảng trung gian student_course)
    students = relationship("Student", secondary=student_course, back_populates="courses")