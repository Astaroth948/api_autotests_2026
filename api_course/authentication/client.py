import allure
from httpx import Response

from api_course.authentication.schema.request import LoginRequestSchema, RefreshRequestSchema
from testdata.routes import APIRoutes
from testdata.allure.text import TitleAction, TitleEntity
from tools.httpx.api_client import APIClient


class AuthenticationClient(APIClient):
    """
    Клиент для работы с /api/v1/authentication
    """

    @allure.step(TitleAction.AUTHORIZE + TitleEntity.A_USER)
    def login_api(self, request: LoginRequestSchema) -> Response:
        """
        Метод выполняет аутентификацию пользователя.

        :param request: Словарь `LoginRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(url=f"{APIRoutes.AUTHENTICATION}/login", json=request.model_dump(by_alias=True))

    @allure.step(TitleAction.UPDATE + TitleEntity.AUTH_TOKEN)
    def refresh_api(self, request: RefreshRequestSchema) -> Response:
        """
        Метод обновляет токен авторизации.

        :param request: Словарь `RefreshRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(url=f"{APIRoutes.AUTHENTICATION}/refresh", json=request.model_dump(by_alias=True))
