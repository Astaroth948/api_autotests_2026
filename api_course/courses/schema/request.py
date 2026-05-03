from pydantic import BaseModel, ConfigDict, Field

from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from tools.fakers import fake


class GetCoursesQuerySchema(BaseModel):
    """
    Описание структуры запроса на получение списка курсов.
    """

    model_config = ConfigDict(populate_by_name=True)

    user_id: str = Field(alias=FieldsAlias.USER_ID)


class CreateCourseRequestSchema(BaseModel):
    """
    Описание структуры запроса на создание курса.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str = Field(
        default_factory=fake.sentence, min_length=FieldsLength.MIN_TITLE, max_length=FieldsLength.MAX_TITLE
    )
    max_score: int | None = Field(alias=FieldsAlias.MAX_SCORE, default_factory=fake.max_score)
    min_score: int | None = Field(alias=FieldsAlias.MIN_SCORE, default_factory=fake.min_score)
    description: str = Field(default_factory=fake.text, min_length=FieldsLength.MIN_DESCRIPTION)
    estimated_time: str | None = Field(
        alias=FieldsAlias.ESTIMATED_TIME,
        default_factory=fake.estimated_time,
        min_length=FieldsLength.MIN_ESTIMATED_TIME,
        max_length=FieldsLength.MAX_ESTIMATED_TIME,
    )
    preview_file_id: str = Field(alias=FieldsAlias.PREVIEW_FILE_ID, default_factory=fake.uuid4)
    created_by_user_id: str = Field(alias=FieldsAlias.CREATED_BY_USER_ID, default_factory=fake.uuid4)


class IncorrectCreateCourseRequestSchema(CreateCourseRequestSchema):
    """
    Описание структуры запроса на создание курса с некорректными данными.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str = Field(default_factory=fake.sentence)
    description: str = Field(default_factory=fake.text)
    estimated_time: str | None = Field(alias=FieldsAlias.ESTIMATED_TIME, default_factory=fake.estimated_time)
    preview_file_id: str = Field(alias=FieldsAlias.PREVIEW_FILE_ID, default_factory=fake.uuid4)
    created_by_user_id: str = Field(alias=FieldsAlias.CREATED_BY_USER_ID, default_factory=fake.uuid4)


class UpdateCourseRequestSchema(BaseModel):
    """
    Описание структуры запроса на обновление курса.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str | None = Field(
        default_factory=fake.sentence, min_length=FieldsLength.MIN_TITLE, max_length=FieldsLength.MAX_TITLE
    )
    max_score: int | None = Field(alias=FieldsAlias.MAX_SCORE, default_factory=fake.max_score)
    min_score: int | None = Field(alias=FieldsAlias.MIN_SCORE, default_factory=fake.min_score)
    description: str | None = Field(default_factory=fake.text, min_length=FieldsLength.MIN_DESCRIPTION)
    estimated_time: str | None = Field(
        alias=FieldsAlias.ESTIMATED_TIME,
        default_factory=fake.estimated_time,
        min_length=FieldsLength.MIN_ESTIMATED_TIME,
        max_length=FieldsLength.MAX_ESTIMATED_TIME,
    )


class IncorrectUpdateCourseRequestSchema(UpdateCourseRequestSchema):
    """
    Описание структуры запроса на обновление курса с некорректными данными.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str | None = Field(default_factory=fake.sentence)
    description: str | None = Field(default_factory=fake.text)
    estimated_time: str | None = Field(alias=FieldsAlias.ESTIMATED_TIME, default_factory=fake.estimated_time)
