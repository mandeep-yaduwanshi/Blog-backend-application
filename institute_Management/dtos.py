from pydantic import BaseModel, EmailStr
from datetime import date


class CourseSchema(BaseModel):
    id: int
    name: str


class BatchSchema(BaseModel):
    id: int
    name: str
    course_id: int



class StudentSchema(BaseModel):
    id: int
    name: str
    email: EmailStr
    batch_id: int



class FeeSchema(BaseModel):
    id: int
    student_id: int
    amount: float
    


