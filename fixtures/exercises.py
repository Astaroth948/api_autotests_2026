import pytest

from api_course.courses.api import CreateCourseData
from api_course.exercises.api import CreateExerciseData, ExercisesApi
from api_course.exercises.schema.request import CreateExerciseRequestSchema
from api_course.users.api import CreateUserData


@pytest.fixture
def exercises_api(function_user: CreateUserData) -> ExercisesApi:
    """
    Фикстура для работы с клиентом и проверками заданий.

    :scope: function.
    """
    return ExercisesApi(user=function_user.authentication_user)


@pytest.fixture
def function_exercise(exercises_api: ExercisesApi, function_course: CreateCourseData) -> CreateExerciseData:
    """
    Фикстура для создания задания.

    :scope: function.
    """
    request = CreateExerciseRequestSchema(course_id=function_course.id)
    return exercises_api.create_exercise(request=request)
