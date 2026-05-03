import pytest

from api_course.courses.api import CoursesApi
from api_course.courses.client import CoursesClient
from api_course.courses.schema.request import CreateCourseRequestSchema
from api_course.courses.schema.response import GetCourseResponseSchema
from api_course.files.api import CreateFileData
from api_course.users.api import CreateUserData
from tools.fakers import fake
from tools.httpx.public_http_builder import get_public_http_client


@pytest.fixture
def unauthorized_courses_client() -> CoursesClient:
    """
    Фикстура инициализации клиента для работы с курсами неавторизованным пользователем.

    :scope: function.
    """
    return CoursesClient(client=get_public_http_client())


@pytest.fixture
def function_list_courses(
    courses_api: CoursesApi, function_user: CreateUserData, function_file: CreateFileData
) -> list[GetCourseResponseSchema]:
    """
    Фикстура для создания списка курсов у одного пользователя.

    :scope: function.
    """
    list_courses = []

    for _ in range(fake.integer(start=3, end=7)):
        request = CreateCourseRequestSchema(preview_file_id=function_file.id, created_by_user_id=function_user.id)
        course_data = courses_api.create_course(request=request)
        list_courses.append(course_data.response)

    return list_courses
