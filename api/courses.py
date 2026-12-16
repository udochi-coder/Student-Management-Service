from fastapi import APIRouter
from models.course import  CourseCreation,CourseResponse
from services import courseservice

router = APIRouter(prefix="/courses", tags=["Courses"])



@router.post("", response_model=CourseResponse, status_code=201)
async def create_course(course: CourseCreation):
    return await courseservice.creating_course(course)


@router.get("/{course_id}", response_model=CourseResponse)
async def get_course(course_id: str):
    return await courseservice.get_course_by_id(course_id)