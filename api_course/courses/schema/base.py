from pydantic import BaseModel, ConfigDict, Field

from api_course.files.schema.base import FileSchema
from api_course.users.schema.base import UserSchema
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength


class CourseSchema(BaseModel):
    """
    Описание структуры курса.
    """

    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str = Field(min_length=FieldsLength.MIN_TITLE, max_length=FieldsLength.MAX_TITLE)
    max_score: int | None = Field(alias=FieldsAlias.MAX_SCORE)
    min_score: int | None = Field(alias=FieldsAlias.MIN_SCORE)
    description: str = Field(min_length=FieldsLength.MIN_DESCRIPTION)
    preview_file: FileSchema = Field(alias=FieldsAlias.PREVIEW_FILE)
    estimated_time: str | None = Field(
        alias=FieldsAlias.ESTIMATED_TIME,
        min_length=FieldsLength.MIN_ESTIMATED_TIME,
        max_length=FieldsLength.MAX_ESTIMATED_TIME,
    )
    created_by_user: UserSchema = Field(alias=FieldsAlias.CREATED_BY_USER)
