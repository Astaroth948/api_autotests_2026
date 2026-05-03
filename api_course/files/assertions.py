from http import HTTPStatus

import allure

from api_course.errors.assertions import ErrorsAssertions
from api_course.errors.schema.response import InternalErrorResponseSchema
from api_course.errors.string import StringErrorsAssertions
from api_course.errors.uuid import UuidErrorsAssertions
from api_course.files.client import FilesClient
from api_course.files.schema.base import FileSchema
from api_course.files.schema.request import CreateFileRequestSchema
from api_course.files.schema.response import GetFileResponseSchema
from config import settings
from testdata.errors.internal import NotFoundErrors
from testdata.fields.alias import FieldsAlias
from testdata.allure.text import TitleAction, TitleCheck, TitleEntity
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("FILES_ASSERTIONS")


class FilesAssertions(Assertions):
    """
    Класс для проверок ошибок файлов.
    """

    def __init__(self):
        super().__init__()
        self.errors = ErrorsAssertions()
        self.string = StringErrorsAssertions()
        self.uuid = UuidErrorsAssertions()

    @allure.step(TitleAction.CHECK + TitleEntity.FILE)
    def file(self, actual: FileSchema, expected: FileSchema):
        """
        Проверяет, что фактические данные файла соответствуют ожидаемым.

        :param actual: Фактические данные файла.
        :param expected: Ожидаемые данные файла.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK + TitleEntity.FILE)

        self.equal(actual=actual.id, expected=expected.id, name=FieldsAlias.ID)
        self.equal(actual=actual.url, expected=expected.url, name=FieldsAlias.URL)
        self.equal(actual=actual.filename, expected=expected.filename, name=FieldsAlias.FILENAME)
        self.equal(actual=actual.directory, expected=expected.directory, name=FieldsAlias.DIRECTORY)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_FILE)
    def get_file_response(self, get_file_response: GetFileResponseSchema, create_file_response: GetFileResponseSchema):
        """
        Проверяет, что ответ на получение файла соответствует ответу на его создание.

        :param get_file_response: Ответ API при запросе данных файла.
        :param create_file_response: Ответ API при создании файла.
        :raises AssertionError: Если данные файла не совпадают.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_FILE)

        self.file(actual=get_file_response.file, expected=create_file_response.file)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_FILE)
    def create_file_response(self, request: CreateFileRequestSchema, response: GetFileResponseSchema):
        """
        Проверяет, что ответ на создание файла соответствует запросу.

        :param request: Исходный запрос на создание файла.
        :param response: Ответ API с данными созданного файла.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_FILE)

        expected_url = f"{settings.http_client_settings.client_url}static/{request.directory}/{request.filename}"

        self.equal(actual=str(response.file.url), expected=expected_url, name=FieldsAlias.URL)
        self.equal(actual=response.file.filename, expected=request.filename, name=FieldsAlias.FILENAME)
        self.equal(actual=response.file.directory, expected=request.directory, name=FieldsAlias.DIRECTORY)

    @allure.step(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_FILE)
    def file_found(self, file_id: str, client: FilesClient):
        """
        Проверяет, что файл существует.

        :param file_id: Идентификатор файла.
        :param client: Объект клиента для поиска файла.
        :raises AssertionError: Если статус код запроса на получение файла не 200
        """
        logger.info(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_FILE)

        response = client.get_file_api(file_id=file_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.OK)

    @allure.step(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_FILE)
    def file_not_found(self, file_id: str, client: FilesClient):
        """
        Проверяет, что файл не существует.

        :param file_id: Идентификатор файла.
        :param client: Объект клиента для поиска файла.
        :raises AssertionError: Если статус код запроса на получение файла не 404
        """
        logger.info(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_FILE)

        response = client.get_file_api(file_id=file_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_FILE)
    def file_not_found_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если файл не найден.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "File not found"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_FILE)

        expected = InternalErrorResponseSchema(details=NotFoundErrors.FILE)
        self.errors.internal.error_response(actual=actual, expected=expected)
