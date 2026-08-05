from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student import StudentCreate


# Create Student
def create_student(db: Session, student: StudentCreate):

    new_student = Student(
        name=student.name,
        email=student.email,
        phone=student.phone,
        course=student.course,
        batch=student.batch
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# Get All Students
def get_all_students(db: Session):
    return db.query(Student).all()