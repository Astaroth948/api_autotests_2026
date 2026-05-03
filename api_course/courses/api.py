from pydantic import BaseModel

from api_course.courses.assertions import CoursesAssertions
from api_course.courses.client import CoursesClient
from api_course.courses.schema.request import CreateCourseRequestSchema
from api_course.courses.schema.response import GetCourseResponseSchema
from tools.httpx.private_http_builder import AuthenticationUserSchema, get_private_http_client


class CreateCourseData(BaseModel):
    """
    Описание структуры данных созданного курса (запрос и ответ).
    """

    request: CreateCourseRequestSchema
    response: GetCourseResponseSchema

    @property
    def id(self) -> str:
        return self.response.course.id


class CoursesApi:
    """
    Класс для работы с клиентом и проверками курсов.
    """

    def __init__(self, user: AuthenticationUserSchema):
        self.client = CoursesClient(client=get_private_http_client(user=user))
        self.assertions = CoursesAssertions()

    def create_course(self, request: CreateCourseRequestSchema) -> CreateCourseData:
        response = self.client.create_course_api(request=request)
        return CreateCourseData(
            request=request, response=GetCourseResponseSchema.model_validate_json(json_data=response.text)
        )
