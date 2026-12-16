from fastapi import APIRouter
from models.enrollment import EnrollmentCreation,GradesAssignment,EnrollmentResponse
from services import enrollmentservice


router = APIRouter(prefix="/enrollments", tags=["Enrollments"])


@router.post("", response_model=EnrollmentResponse, status_code=201)
async def enrolling_student(enrollment: EnrollmentCreation):
    return await enrollmentservice.enroll_student(enrollment)


@router.patch("/grade", response_model=EnrollmentResponse)
async def enrollment_grades(grade: GradesAssignment):
    return await enrollmentservice.assign_grades(grade)

