from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum

class UserJob(str, Enum):
    student = "student"
    facilitator = "facilitator"

class UserCreation(BaseModel):
    name: str
    email: EmailStr
    role:UserJob

class UserLogin(BaseModel):
    id:str
    name:str
    email:EmailStr
    role:UserJob
