from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from testdata.fields.alias import FieldsAlias


class ValidationErrorSchema(BaseModel):
    """
    Описание структуры ошибки валидации API.
    """

    model_config = ConfigDict(populate_by_name=True)

    type: str
    input: Any
    context: dict[str, Any] = Field(alias=FieldsAlias.CONTEXT)
    message: str = Field(alias=FieldsAlias.MESSAGE)
    location: list[str] = Field(alias=FieldsAlias.LOCATION)
