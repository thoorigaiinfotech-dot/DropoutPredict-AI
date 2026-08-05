from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.schemas.student import StudentCreate
from app.services.student_service import create_student, get_all_students

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Add Student
@router.post("/")
def add_student(student: StudentCreate, db: Session = Depends(get_db)):
    return create_student(db, student)


# Get All Students
@router.get("/")
def view_students(db: Session = Depends(get_db)):
    return get_all_students(db)