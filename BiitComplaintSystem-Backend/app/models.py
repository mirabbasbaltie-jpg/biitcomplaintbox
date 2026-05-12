from sqlalchemy import String, Integer, DateTime, ForeignKey, Text, Date, Time, LargeBinary, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base
from datetime import datetime

class Admin(Base):
    __tablename__ = "Admin"
    admin_id: Mapped[str] = mapped_column(String(20), primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    password: Mapped[str] = mapped_column(String(100))

class Student(Base):
    __tablename__ = "Students"
    registration_id: Mapped[str] = mapped_column(String(20), primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    password: Mapped[str] = mapped_column(String(100))
    genuine_score: Mapped[int] = mapped_column(Integer, default=100)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

class Teacher(Base):
    __tablename__ = "Teachers"
    teacher_id: Mapped[str] = mapped_column(String(20), primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    password: Mapped[str] = mapped_column(String(100))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

class Category(Base):
    __tablename__ = "Categories"
    category_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category_name: Mapped[str] = mapped_column(String(100), unique=True)

class Subcategory(Base):
    __tablename__ = "Subcategories"
    subcategory_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    subcategory_name: Mapped[str] = mapped_column(String(100))
    category_id: Mapped[int] = mapped_column(ForeignKey("Categories.category_id"))

class Complaint(Base):
    __tablename__ = "AllComplaints"
    complaint_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("Categories.category_id"))
    subcategory_id: Mapped[int] = mapped_column(ForeignKey("Subcategories.subcategory_id"))
    location: Mapped[str] = mapped_column(String(255))
    incident_date: Mapped[datetime.date] = mapped_column(Date)
    incident_time: Mapped[datetime.time] = mapped_column(Time)
    description: Mapped[str] = mapped_column(Text)
    evidence_image: Mapped[bytes | None] = mapped_column(LargeBinary, nullable=True)
    evidence_image_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    effectiveness: Mapped[str] = mapped_column(String(10), default="low")
    status: Mapped[str] = mapped_column(String(20), default="pending")
    submitted_by_type: Mapped[str] = mapped_column(String(10))
    submitted_by_id: Mapped[str] = mapped_column(String(20))
    submitted_by_name: Mapped[str] = mapped_column(String(100))
    submitted_dt: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Committee(Base):
    __tablename__ = "Committee"
    member_id: Mapped[str] = mapped_column(String(20), primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    password: Mapped[str] = mapped_column(String(100))
    category_id: Mapped[int] = mapped_column(ForeignKey("Categories.category_id"))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
