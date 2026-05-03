from pydantic import BaseModel

from api_course.exercises.assertions import ExercisesAssertions
from api_course.exercises.client import ExercisesClient
from api_course.exercises.schema.request import CreateExerciseRequestSchema
from api_course.exercises.schema.response import GetExerciseResponseSchema
from tools.httpx.private_http_builder import AuthenticationUserSchema, get_private_http_client


class CreateExerciseData(BaseModel):
    """
    Описание структуры данных созданного задания (запрос и ответ).
    """

    request: CreateExerciseRequestSchema
    response: GetExerciseResponseSchema

    @property
    def id(self) -> str:
        return self.response.exercise.id


class ExercisesApi:
    """
    Класс для работы с клиентом и проверками заданий.
    """

    def __init__(self, user: AuthenticationUserSchema):
        self.client = ExercisesClient(client=get_private_http_client(user=user))
        self.assertions = ExercisesAssertions()

    def create_exercise(self, request: CreateExerciseRequestSchema) -> CreateExerciseData:
        response = self.client.create_exercise_api(request=request)
        return CreateExerciseData(
            request=request, response=GetExerciseResponseSchema.model_validate_json(json_data=response.text)
        )
