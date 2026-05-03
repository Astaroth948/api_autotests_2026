from pydantic import BaseModel, ConfigDict, Field

from api_course.errors.schema.base import ValidationErrorSchema
from testdata.fields.alias import FieldsAlias


class ValidationErrorResponseSchema(BaseModel):
    """
    Описание структуры ответа API с ошибкой валидации.
    """

    model_config = ConfigDict(populate_by_name=True)

    details: list[ValidationErrorSchema] = Field(alias=FieldsAlias.DETAILS)


class InternalErrorResponseSchema(BaseModel):
    """
    Описание структуры ответа API с внутренней ошибкой.
    """

    model_config = ConfigDict(populate_by_name=True)

    details: str = Field(alias=FieldsAlias.DETAILS)
