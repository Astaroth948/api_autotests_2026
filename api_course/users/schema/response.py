from pydantic import BaseModel

from api_course.users.schema.base import UserSchema


class GetUserResponseSchema(BaseModel):
    """
    Описание структуры запроса получения пользователя.
    """

    user: UserSchema
