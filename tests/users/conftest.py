import pytest

from api_course.users.api import CreateUserData, UsersApi
from api_course.users.private_client import PrivateUsersClient
from api_course.users.schema.request import CreateUserRequestSchema
from tools.httpx.public_http_builder import get_public_http_client


@pytest.fixture
def function_create_user(public_users_api: UsersApi) -> CreateUserData:
    """
    Фикстура для создания пользователя.

    :scope: function.
    """
    request = CreateUserRequestSchema()
    return public_users_api.create_user(request=request)


@pytest.fixture
def unauthorized_users_client() -> PrivateUsersClient:
    """
    Фикстура инициализации клиента для работы с пользователями неавторизованным пользователем.

    :scope: function.
    """
    return PrivateUsersClient(client=get_public_http_client())
