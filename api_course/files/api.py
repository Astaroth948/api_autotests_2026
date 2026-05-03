from pydantic import BaseModel

from api_course.files.assertions import FilesAssertions
from api_course.files.client import FilesClient
from api_course.files.schema.request import CreateFileRequestSchema
from api_course.files.schema.response import GetFileResponseSchema
from tools.httpx.private_http_builder import AuthenticationUserSchema, get_private_http_client


class CreateFileData(BaseModel):
    """
    Описание структуры данных созданного файла (запрос и ответ).
    """

    request: CreateFileRequestSchema
    response: GetFileResponseSchema

    @property
    def id(self) -> str:
        return self.response.file.id


class FilesApi:
    """
    Класс для работы с клиентом и проверками файлов.
    """

    def __init__(self, user: AuthenticationUserSchema):
        self.client = FilesClient(client=get_private_http_client(user=user))
        self.assertions = FilesAssertions()

    def create_file(self, request: CreateFileRequestSchema) -> CreateFileData:
        response = self.client.create_file_api(request=request)
        return CreateFileData(
            request=request, response=GetFileResponseSchema.model_validate_json(json_data=response.text)
        )
