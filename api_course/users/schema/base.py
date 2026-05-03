from pydantic import BaseModel, ConfigDict, EmailStr, Field

from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength


class UserSchema(BaseModel):
    """
    Описание структуры пользователя.
    """

    model_config = ConfigDict(populate_by_name=True)

    id: str
    email: EmailStr = Field(min_length=FieldsLength.MIN_EMAIL, max_length=FieldsLength.MAX_EMAIL)
    last_name: str = Field(
        alias=FieldsAlias.LAST_NAME, min_length=FieldsLength.MIN_LAST_NAME, max_length=FieldsLength.MAX_LAST_NAME
    )
    first_name: str = Field(
        alias=FieldsAlias.FIRST_NAME, min_length=FieldsLength.MIN_FIRST_NAME, max_length=FieldsLength.MAX_FIRST_NAME
    )
    middle_name: str = Field(
        alias=FieldsAlias.MIDDLE_NAME, min_length=FieldsLength.MIN_MIDDLE_NAME, max_length=FieldsLength.MAX_MIDDLE_NAME
    )
