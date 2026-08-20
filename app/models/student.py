from sqlalchemy import Column, Integer, String
from app.database.base import Base

class Student (Base):
    __tablename__  = "students"
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_code = Column(String(100), nullable=False)
    full_name = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    class_id = Column(Integer)
    

    
    