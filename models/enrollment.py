from pydantic import BaseModel, Field
from typing import Optional



class EnrollmentCreation(BaseModel):
    student_id:str
    course_id:str


class GradesAssignment(BaseModel):
    student_id:str
    course_id:str
    grade: float = Field(ge=0, le=100)

class EnrollmentResponse(BaseModel):
    id:str
    student_id:str
    course_id:str
    grade: Optional[float] = None