from pydantic import BaseModel

from api_course.files.schema.base import FileSchema


class GetFileResponseSchema(BaseModel):
    """
    Описание структуры ответа получения файла.
    """

    file: FileSchema
