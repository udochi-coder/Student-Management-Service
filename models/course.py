from pydantic import BaseModel
from typing import Optional



class CourseCreation(BaseModel):
    title:str
    description:str
    facilitator_name:str

class CourseResponse(BaseModel):
    id:str
    title:str
    description:str
    facilitator_name:str