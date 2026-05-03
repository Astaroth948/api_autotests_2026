import allure
from httpx import Response

from api_course.users.schema.request import CreateUserRequestSchema
from testdata.routes import APIRoutes
from testdata.allure.text import TitleAction, TitleEntity
from tools.httpx.api_client import APIClient


class PublicUsersClient(APIClient):
    """
    Клиент для работы с /api/v1/users
    """

    @allure.step(TitleAction.CREATE + TitleEntity.A_USER)
    def create_user_api(self, request: CreateUserRequestSchema) -> Response:
        """
        Метод создает пользователя.

        :param request: Словарь `CreateUserRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(url=APIRoutes.USERS, json=request.model_dump(by_alias=True))
