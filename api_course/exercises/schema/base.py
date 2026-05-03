from pydantic import BaseModel, ConfigDict, Field

from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength


class ExerciseSchema(BaseModel):
    """
    Описание структуры задания.
    """

    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str = Field(min_length=FieldsLength.MIN_TITLE, max_length=FieldsLength.MAX_TITLE)
    course_id: str = Field(alias=FieldsAlias.COURSE_ID)
    max_score: int = Field(alias=FieldsAlias.MAX_SCORE)
    min_score: int = Field(alias=FieldsAlias.MIN_SCORE)
    order_index: int = Field(alias=FieldsAlias.ORDER_INDEX)
    description: str = Field(min_length=FieldsLength.MIN_DESCRIPTION)
    estimated_time: str = Field(
        alias=FieldsAlias.ESTIMATED_TIME,
        min_length=FieldsLength.MIN_ESTIMATED_TIME,
        max_length=FieldsLength.MAX_ESTIMATED_TIME,
    )
