import allure
from httpx import Response

from api_course.users.schema.request import UpdateUserRequestSchema
from testdata.routes import APIRoutes
from testdata.allure.text import TitleAction, TitleEntity
from tools.httpx.api_client import APIClient


class PrivateUsersClient(APIClient):
    """
    Клиент для работы с /api/v1/users
    """

    @allure.step(TitleAction.GET + TitleEntity.A_CURRENT_USER)
    def get_user_me_api(self) -> Response:
        """
        Метод получения текущего пользователя.

        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(url=f"{APIRoutes.USERS}/me")

    @allure.step(TitleAction.GET + TitleEntity.A_USER + TitleEntity.BY_ID + "{user_id}")
    def get_user_api(self, user_id: str) -> Response:
        """
        Метод получения пользователя по идентификатору.

        :param user_id: Идентификатор пользователя.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(url=f"{APIRoutes.USERS}/{user_id}")

    @allure.step(TitleAction.UPDATE + TitleEntity.A_USER + TitleEntity.BY_ID + "{user_id}")
    def update_user_api(self, user_id: str, request: UpdateUserRequestSchema) -> Response:
        """
        Метод обновления пользователя по идентификатору.

        :param user_id: Идентификатор пользователя.
        :param request: Словарь `UpdateUserRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.patch(url=f"{APIRoutes.USERS}/{user_id}", json=request.model_dump(by_alias=True, exclude_none=True))

    @allure.step(TitleAction.DELETE + TitleEntity.A_USER + TitleEntity.BY_ID + "{user_id}")
    def delete_user_api(self, user_id: str) -> Response:
        """
        Метод удаления пользователя по идентификатору.

        :param user_id: Идентификатор пользователя.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(url=f"{APIRoutes.USERS}/{user_id}")
