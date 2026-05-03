from pydantic import BaseModel, ConfigDict, Field

from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from tools.fakers import fake


class GetExercisesQuerySchema(BaseModel):
    """
    Описание структуры запроса на получение списка заданий.
    """

    model_config = ConfigDict(populate_by_name=True)

    course_id: str = Field(alias=FieldsAlias.COURSE_ID)


class CreateExerciseRequestSchema(BaseModel):
    """
    Описание структуры запроса на создание задания.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str = Field(
        default_factory=fake.sentence, min_length=FieldsLength.MIN_TITLE, max_length=FieldsLength.MAX_TITLE
    )
    course_id: str = Field(alias=FieldsAlias.COURSE_ID, default_factory=fake.uuid4)
    max_score: int = Field(alias=FieldsAlias.MAX_SCORE, default_factory=fake.max_score)
    min_score: int = Field(alias=FieldsAlias.MIN_SCORE, default_factory=fake.min_score)
    order_index: int | None = Field(alias=FieldsAlias.ORDER_INDEX, default_factory=fake.integer)
    description: str = Field(default_factory=fake.text, min_length=FieldsLength.MIN_DESCRIPTION)
    estimated_time: str = Field(
        alias=FieldsAlias.ESTIMATED_TIME,
        default_factory=fake.estimated_time,
        min_length=FieldsLength.MIN_ESTIMATED_TIME,
        max_length=FieldsLength.MAX_ESTIMATED_TIME,
    )


class IncorrectCreateExerciseRequestSchema(CreateExerciseRequestSchema):
    """
    Описание структуры запроса на создание задания с некорректными данными.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str = Field(default_factory=fake.sentence)
    description: str = Field(default_factory=fake.text)
    estimated_time: str = Field(alias=FieldsAlias.ESTIMATED_TIME, default_factory=fake.estimated_time)


class UpdateExerciseRequestSchema(BaseModel):
    """
    Описание структуры запроса на обновление задания.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str | None = Field(
        default_factory=fake.sentence, min_length=FieldsLength.MIN_TITLE, max_length=FieldsLength.MAX_TITLE
    )
    max_score: int | None = Field(alias=FieldsAlias.MAX_SCORE, default_factory=fake.max_score)
    min_score: int | None = Field(alias=FieldsAlias.MIN_SCORE, default_factory=fake.min_score)
    order_index: int | None = Field(alias=FieldsAlias.ORDER_INDEX, default_factory=fake.integer)
    description: str | None = Field(default_factory=fake.text, min_length=FieldsLength.MIN_DESCRIPTION)
    estimated_time: str | None = Field(
        alias=FieldsAlias.ESTIMATED_TIME,
        default_factory=fake.estimated_time,
        min_length=FieldsLength.MIN_ESTIMATED_TIME,
        max_length=FieldsLength.MAX_ESTIMATED_TIME,
    )


class IncorrectUpdateExerciseRequestSchema(UpdateExerciseRequestSchema):
    """
    Описание структуры запроса на обновление задания с некорректными данными.
    """

    model_config = ConfigDict(populate_by_name=True)

    title: str | None = Field(default_factory=fake.sentence)
    description: str | None = Field(default_factory=fake.text)
    estimated_time: str | None = Field(alias=FieldsAlias.ESTIMATED_TIME, default_factory=fake.estimated_time)
