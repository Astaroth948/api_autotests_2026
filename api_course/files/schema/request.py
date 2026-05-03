from pydantic import BaseModel, Field, FilePath

from testdata.fields.length import FieldsLength
from tools.fakers import fake


class CreateFileRequestSchema(BaseModel):
    """
    Описание структуры запроса на создание файла.
    """

    filename: str = Field(
        default_factory=lambda: f"{fake.uuid4()}.png",
        min_length=FieldsLength.MIN_FILENAME,
        max_length=FieldsLength.MAX_FILENAME,
    )
    directory: str = Field(
        default="tests", min_length=FieldsLength.MIN_DIRECTORY, max_length=FieldsLength.MAX_DIRECTORY
    )
    upload_file: FilePath


class IncorrectCreateFileRequestSchema(CreateFileRequestSchema):
    """
    Описание структуры запроса на создание файла с некорректными данными.
    """

    filename: str = Field(default_factory=lambda: f"{fake.uuid4()}.png")
    directory: str = Field(default="tests")
