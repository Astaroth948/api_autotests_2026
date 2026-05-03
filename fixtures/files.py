import pytest

from api_course.files.api import CreateFileData, FilesApi
from api_course.files.schema.request import CreateFileRequestSchema
from api_course.users.api import CreateUserData
from testdata.files.files import TestDataFiles


@pytest.fixture
def files_api(function_user: CreateUserData) -> FilesApi:
    """
    Фикстура для работы с клиентом и проверками файлов.

    :scope: function.
    """
    return FilesApi(user=function_user.authentication_user)


@pytest.fixture
def function_file(files_api: FilesApi) -> CreateFileData:
    """
    Фикстура для создания файла.

    :scope: function.
    """
    request = CreateFileRequestSchema(upload_file=TestDataFiles.IMAGE_1)
    return files_api.create_file(request=request)
