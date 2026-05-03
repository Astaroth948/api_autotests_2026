import pytest

from api_course.users.api import CreateUserData, UsersApi
from api_course.users.schema.request import CreateUserRequestSchema


@pytest.fixture
def public_users_api() -> UsersApi:
    """
    Фикстура для работы с клиентом и проверками пользователей (публичный клиент).

    :scope: function.
    """
    return UsersApi()


@pytest.fixture
def function_user(public_users_api: UsersApi) -> CreateUserData:
    """
    Фикстура создания пользователя для дальнейшей авторизации.

    :scope: function.
    """
    request = CreateUserRequestSchema()
    return public_users_api.create_user(request=request)


@pytest.fixture
def private_users_api(function_user: CreateUserData) -> UsersApi:
    """
    Фикстура для работы с клиентом и проверками пользователей (приватный клиент).

    :scope: function.
    """
    return UsersApi(function_user.authentication_user)
