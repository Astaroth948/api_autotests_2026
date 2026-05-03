from pydantic import BaseModel

from api_course.authentication.schema.base import TokenSchema


class LoginResponseSchema(BaseModel):
    """
    Описание структуры ответа аутентификации.
    """

    token: TokenSchema
