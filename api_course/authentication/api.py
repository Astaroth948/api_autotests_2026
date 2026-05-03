from api_course.authentication.assertions import AuthenticationAssertions
from api_course.authentication.client import AuthenticationClient
from api_course.authentication.schema.request import LoginRequestSchema, RefreshRequestSchema
from api_course.authentication.schema.response import LoginResponseSchema
from tools.httpx.public_http_builder import get_public_http_client


class AuthenticationApi:
    """
    Класс для работы с клиентом и проверками аутентификации.
    """

    def __init__(self):
        self.client = AuthenticationClient(client=get_public_http_client())
        self.assertions = AuthenticationAssertions()

    def login(self, request: LoginRequestSchema) -> LoginResponseSchema:
        response = self.client.login_api(request=request)
        return LoginResponseSchema.model_validate_json(json_data=response.text)

    def refresh_token(self, request: RefreshRequestSchema) -> LoginResponseSchema:
        response = self.client.refresh_api(request=request)
        return LoginResponseSchema.model_validate_json(json_data=response.text)
