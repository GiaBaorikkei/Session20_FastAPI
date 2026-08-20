from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.services.student import get_students, create_student
from app.schemas.student import CreateStudent

router_student = APIRouter(
    prefix="/students",
    tags=["Student"]
)

@router_student.get("")
def get_all_student(db:Session = Depends(get_db)):
    return get_students(db)

@router_student.post("")
def add_student(student:CreateStudent, db: Session= Depends(get_db)):
    return create_student(student, db)