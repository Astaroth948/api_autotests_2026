import pytest

from api_course.courses.api import CreateCourseData
from api_course.exercises.api import ExercisesApi
from api_course.exercises.client import ExercisesClient
from api_course.exercises.schema.request import CreateExerciseRequestSchema
from api_course.exercises.schema.response import GetExerciseResponseSchema
from tools.fakers import fake
from tools.httpx.public_http_builder import get_public_http_client


@pytest.fixture
def unauthorized_exercises_client() -> ExercisesClient:
    """
    Фикстура инициализации клиента для работы с заданиями неавторизованным пользователем.

    :scope: function.
    """
    return ExercisesClient(client=get_public_http_client())


@pytest.fixture
def function_list_exercises(
    exercises_api: ExercisesApi, function_course: CreateCourseData
) -> list[GetExerciseResponseSchema]:
    """
    Фикстура для создания списка заданий у одного курса.

    :scope: function.
    """
    list_exercises = []

    for _ in range(fake.integer(start=3, end=7)):
        request = CreateExerciseRequestSchema(course_id=function_course.id)
        exercise_data = exercises_api.create_exercise(request=request)
        list_exercises.append(exercise_data.response)

    return list_exercises
