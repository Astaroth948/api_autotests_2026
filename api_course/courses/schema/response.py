from pydantic import BaseModel

from api_course.courses.schema.base import CourseSchema


class GetCourseResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение курса.
    """

    course: CourseSchema


class GetCoursesResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение списка курсов.
    """

    courses: list[CourseSchema]
