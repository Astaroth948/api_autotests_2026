from pydantic import BaseModel, Field, HttpUrl

from testdata.fields.length import FieldsLength


class FileSchema(BaseModel):
    """
    Описание структуры файла.
    """

    id: str
    url: HttpUrl = Field(min_length=FieldsLength.MIN_URL, max_length=FieldsLength.MAX_URL)
    filename: str = Field(min_length=FieldsLength.MIN_FILENAME, max_length=FieldsLength.MAX_FILENAME)
    directory: str = Field(min_length=FieldsLength.MIN_DIRECTORY, max_length=FieldsLength.MAX_DIRECTORY)
