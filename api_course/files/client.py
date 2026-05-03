import allure
from httpx import Response

from api_course.files.schema.request import CreateFileRequestSchema
from testdata.routes import APIRoutes
from testdata.allure.text import TitleAction, TitleEntity
from tools.httpx.api_client import APIClient


class FilesClient(APIClient):
    """
    Клиент для работы с /api/v1/files
    """

    @allure.step(TitleAction.GET + TitleEntity.FILE + TitleEntity.BY_ID + "{file_id}")
    def get_file_api(self, file_id: str) -> Response:
        """
        Метод получения файла по идентификатору.

        :param file_id: Идентификатор файла.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(url=f"{APIRoutes.FILES}/{file_id}")

    @allure.step(TitleAction.CREATE + TitleEntity.FILE)
    def create_file_api(self, request: CreateFileRequestSchema) -> Response:
        """
        Метод создания файла.

        :param request: Словарь `CreateFileRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(
            url=APIRoutes.FILES,
            data=request.model_dump(by_alias=True, exclude={'upload_file'}),
            files={"upload_file": request.upload_file.read_bytes()},
        )

    @allure.step(TitleAction.DELETE + TitleEntity.FILE + TitleEntity.BY_ID + "{file_id}")
    def delete_file_api(self, file_id: str) -> Response:
        """
        Метод удаления файла по идентификатору.

        :param file_id: Идентификатор файла.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(url=f"{APIRoutes.FILES}/{file_id}")
