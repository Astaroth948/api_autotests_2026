import pytest

from api_course.files.client import FilesClient
from tools.httpx.public_http_builder import get_public_http_client


@pytest.fixture
def unauthorized_files_client() -> FilesClient:
    """
    Фикстура инициализации клиента для работы с файлами неавторизованным пользователем.

    :scope: function.
    """
    return FilesClient(client=get_public_http_client())
