from pydantic import BaseModel, ConfigDict, EmailStr, Field

from testdata.fields.alias import FieldsAlias
from tools.fakers import fake


class LoginRequestSchema(BaseModel):
    """
    Описание структуры запроса на аутентификацию.
    """

    email: EmailStr = Field(default_factory=fake.email)
    password: str = Field(default_factory=fake.password)


class IncorrectEmailLoginRequestSchema(LoginRequestSchema):
    """
    Описание структуры запроса на аутентификацию с некоррекным email.
    """

    email: str


class RefreshRequestSchema(BaseModel):
    """
    Описание структуры запроса для обновления токена.
    """

    model_config = ConfigDict(populate_by_name=True)

    refresh_token: str = Field(alias=FieldsAlias.REFRESH_TOKEN, default_factory=fake.uuid4)
