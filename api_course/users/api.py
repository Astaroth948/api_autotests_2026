from pydantic import BaseModel, EmailStr

from api_course.users.assertions import UsersAssertions
from api_course.users.private_client import PrivateUsersClient
from api_course.users.public_client import PublicUsersClient
from api_course.users.schema.request import CreateUserRequestSchema
from api_course.users.schema.response import GetUserResponseSchema
from tools.httpx.private_http_builder import AuthenticationUserSchema, get_private_http_client
from tools.httpx.public_http_builder import get_public_http_client


class CreateUserData(BaseModel):
    """
    Описание структуры данных созданного пользователя (запрос и ответ).
    """

    request: CreateUserRequestSchema
    response: GetUserResponseSchema

    @property
    def id(self) -> str:
        return self.response.user.id

    @property
    def email(self) -> EmailStr:
        return self.request.email

    @property
    def password(self) -> str:
        return self.request.password

    @property
    def authentication_user(self) -> AuthenticationUserSchema:
        return AuthenticationUserSchema(email=self.email, password=self.password)


class UsersApi:
    """
    Класс для работы с клиентом и проверками пользователей.
    """

    def __init__(self, user: AuthenticationUserSchema | None = None):
        if user is None:
            client = PublicUsersClient(client=get_public_http_client())
        else:
            client = PrivateUsersClient(client=get_private_http_client(user=user))
        self.client = client
        self.assertions = UsersAssertions()

    def create_user(self, request: CreateUserRequestSchema) -> CreateUserData:
        response = self.client.create_user_api(request=request)
        return CreateUserData(
            request=request, response=GetUserResponseSchema.model_validate_json(json_data=response.text)
        )
