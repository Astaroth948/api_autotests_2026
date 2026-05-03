import pytest

from api_course.authentication.api import AuthenticationApi


@pytest.fixture
def authentication_api() -> AuthenticationApi:
    """
    Фикстура для работы с клиентом и проверками аутентификации.

    :scope: function.
    """
    return AuthenticationApi()
