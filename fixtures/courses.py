import pytest

from api_course.courses.api import CoursesApi, CreateCourseData
from api_course.courses.schema.request import CreateCourseRequestSchema
from api_course.files.api import CreateFileData
from api_course.users.api import CreateUserData


@pytest.fixture
def courses_api(function_user: CreateUserData) -> CoursesApi:
    """
    Фикстура для работы с клиентом и проверками курсов.

    :scope: function.
    """
    return CoursesApi(user=function_user.authentication_user)


@pytest.fixture
def function_course(
    courses_api: CoursesApi, function_user: CreateUserData, function_file: CreateFileData
) -> CreateCourseData:
    """
    Фикстура для создания курса.

    :scope: function.
    """
    request = CreateCourseRequestSchema(preview_file_id=function_file.id, created_by_user_id=function_user.id)
    return courses_api.create_course(request=request)
