from pydantic import BaseModel, Field

from testdata.fields.alias import FieldsAlias


class TokenSchema(BaseModel):
    """
    Описание структуры аутентификационных токенов.
    """

    token_type: str = Field(alias=FieldsAlias.TOKEN_TYPE)
    access_token: str = Field(alias=FieldsAlias.ACCESS_TOKEN)
    refresh_token: str = Field(alias=FieldsAlias.REFRESH_TOKEN)
