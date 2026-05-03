from typing import Any

import allure
from httpx import URL, Client, QueryParams, Response
from httpx._types import RequestData, RequestFiles

from testdata.allure.text import HttpMethod, TitleAction, TitleEntity


class APIClient:
    def __init__(self, client: Client):
        self.client = client

    @allure.step(TitleAction.SEND_REQUEST + HttpMethod.GET + TitleEntity.ON_URL + "{url}")
    def get(self, url: URL | str, params: QueryParams | None = None) -> Response:
        """
        Выполняет GET-запрос.

        :param url: URL-адрес эндпоинта.
        :param params: GET-параметры запроса (например, ?key=value).
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.client.get(url=url, params=params)

    @allure.step(TitleAction.SEND_REQUEST + HttpMethod.POST + TitleEntity.ON_URL + "{url}")
    def post(
        self,
        url: URL | str,
        json: Any | None = None,
        data: RequestData | None = None,
        files: RequestFiles | None = None,
    ) -> Response:
        """
        Выполняет POST-запрос.

        :param url: URL-адрес эндпоинта.
        :param json: Данные в формате JSON.
        :param data: Форматированные данные формы (например, application/x-www-form-urlencoded).
        :param files: Файлы для загрузки на сервер.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.client.post(url=url, json=json, data=data, files=files)

    @allure.step(TitleAction.SEND_REQUEST + HttpMethod.PATCH + TitleEntity.ON_URL + "{url}")
    def patch(self, url: URL | str, json: Any | None = None) -> Response:
        """
        Выполняет PATCH-запрос (частичное обновление данных).

        :param url: URL-адрес эндпоинта.
        :param json: Данные для обновления в формате JSON.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.client.patch(url=url, json=json)

    @allure.step(TitleAction.SEND_REQUEST + HttpMethod.DELETE + TitleEntity.ON_URL + "{url}")
    def delete(self, url: URL | str) -> Response:
        """
        Выполняет DELETE-запрос (удаление данных).

        :param url: URL-адрес эндпоинта.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.client.delete(url=url)
