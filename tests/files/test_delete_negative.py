from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.files.api import CreateFileData, FilesApi
from api_course.files.client import FilesClient
from testdata.fields.alias import FieldsAlias
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.DELETING + TitleEntity.A_FILE + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.delete
@pytest.mark.files
@pytest.mark.regression
@allure.epic(AllureEpic.FILES)
@allure.parent_suite(AllureEpic.FILES)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestFilesDeleteNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + FieldsAlias.FILE_ID_PATH)
    def test_delete_file_with_empty_file_id(self, files_api: FilesApi):
        file_id = ''
        response = files_api.client.delete_file_api(file_id=file_id)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + FieldsAlias.FILE_ID_PATH)
    def test_delete_file_with_incorrect_file_id(self, files_api: FilesApi):
        file_id = 'incorrect-file-id'
        response = files_api.client.delete_file_api(file_id=file_id)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.FILE_ID_PATH, input_value=file_id, actual=response_data
        )
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + FieldsAlias.FILE_ID_PATH)
    def test_delete_file_with_nonexistent_file_id(self, files_api: FilesApi):
        file_id = fake.uuid4()
        response = files_api.client.delete_file_api(file_id=file_id)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.file_not_found_response(actual=response_data)
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_delete_file_unauthorized_user(
        self, unauthorized_files_client: FilesClient, function_file: CreateFileData, files_api: FilesApi
    ):
        response = unauthorized_files_client.delete_file_api(file_id=function_file.id)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.errors.not_authenticated_response(actual=response_data)
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
