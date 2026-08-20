from app.models.student import Student
from app.schemas.student import CreateStudent
from app.models.classroom import Classroom

def get_students(db):
    student = db.query(Student).all()
    return {
        "message": "Lấy tất cả danh sách sản phẩm",
        "data": student
    }
    
def create_student(student: CreateStudent, db):
    new_student = Student(
        student_code=student.student_code,
        full_name=student.full_name,
        email=student.email,
        class_id=student.class_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Thêm sinh viên thành công.",
        "data": new_student
    }
    