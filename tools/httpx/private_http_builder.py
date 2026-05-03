from functools import lru_cache

from httpx import Client
from pydantic import BaseModel, EmailStr

from api_course.authentication.api import AuthenticationApi
from api_course.authentication.schema.request import LoginRequestSchema
from config import settings
from tools.httpx.event_hooks import curl_event_hook, log_request_event_hook, log_response_event_hook


class AuthenticationUserSchema(BaseModel, frozen=True):
    """
    Описание структуры кэшируемого запроса на аутентификацию.
    """

    email: EmailStr
    password: str


@lru_cache(maxsize=None)
def get_private_http_client(user: AuthenticationUserSchema) -> Client:
    """
    Функция создаёт кэшируемый экземпляр httpx.Client с авторизованным пользователем.

    :param user: Данные для авторизации в виде словаря `AuthenticationUserSchema`.
    :return: Готовый к использованию объект httpx.Client.
    """
    authentication_api = AuthenticationApi()

    request = LoginRequestSchema(email=user.email, password=user.password)
    response = authentication_api.login(request=request)

    return Client(
        timeout=settings.http_client_settings.timeout,
        base_url=settings.http_client_settings.client_url,
        headers={"Authorization": f"Bearer {response.token.access_token}"},
        event_hooks={"request": [curl_event_hook, log_request_event_hook], "response": [log_response_event_hook]},
    )
