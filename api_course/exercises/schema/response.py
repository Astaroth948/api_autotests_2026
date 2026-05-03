from pydantic import BaseModel

from api_course.exercises.schema.base import ExerciseSchema


class GetExerciseResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение задания.
    """

    exercise: ExerciseSchema


class GetExercisesResponseSchema(BaseModel):
    """
    Описание структуры ответа на получение списка заданий.
    """

    exercises: list[ExerciseSchema]
