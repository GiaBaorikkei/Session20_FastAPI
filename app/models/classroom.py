from sqlalchemy import Column, String, Integer
from app.database.base import Base

class Classroom (Base):
    __tablename__ = "classrooms"
    id = Column(Integer, primary_key=True, autoincrement=True)
    class_code = Column(String(100), nullable=False)
    class_name = Column(String(100), nullable=False)