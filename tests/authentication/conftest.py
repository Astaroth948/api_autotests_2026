import pytest

from api_course.authentication.api import AuthenticationApi
from api_course.authentication.schema.request import LoginRequestSchema
from api_course.authentication.schema.response import LoginResponseSchema
from api_course.users.api import CreateUserData


@pytest.fixture
def function_login(authentication_api: AuthenticationApi, function_user: CreateUserData) -> LoginResponseSchema:
    """
    Фикстура для авторизации.

    :scope: function.
    """
    login_request = LoginRequestSchema(email=function_user.email, password=function_user.password)
    login_response_data = authentication_api.login(request=login_request)
    return login_response_data
