from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.files.api import FilesApi
from api_course.files.client import FilesClient
from api_course.files.schema.request import CreateFileRequestSchema, IncorrectCreateFileRequestSchema
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from testdata.files.files import TestDataFiles
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError

TITLE = TitleAction.CREATING + TitleEntity.A_FILE + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.post
@pytest.mark.files
@pytest.mark.regression
@allure.epic(AllureEpic.FILES)
@allure.parent_suite(AllureEpic.FILES)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestFilesPostNegative:

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_SHORT_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, min_length",
        [
            ("filename", FieldsAlias.FILENAME, FieldsLength.MIN_FILENAME),
            ("directory", FieldsAlias.DIRECTORY, FieldsLength.MIN_DIRECTORY),
        ],
    )
    def test_create_file_with_too_short_fields(self, field: str, alias: str, min_length: int, files_api: FilesApi):
        value = ""
        request = IncorrectCreateFileRequestSchema(**{field: value}, upload_file=TestDataFiles.IMAGE_1)
        response = files_api.client.create_file_api(request=request)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.string.field_with_too_short_value_response(
            input_field=alias, input_value=value, actual=response_data, min_length=min_length
        )
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_LONG_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, max_length",
        [
            ("filename", FieldsAlias.FILENAME, FieldsLength.MAX_FILENAME),
            ("directory", FieldsAlias.DIRECTORY, FieldsLength.MAX_DIRECTORY),
        ],
    )
    def test_create_file_with_too_long_fields(self, field: str, alias: str, max_length: int, files_api: FilesApi):
        value = "f" * (max_length + 1)
        request = IncorrectCreateFileRequestSchema(**{field: value}, upload_file=TestDataFiles.IMAGE_1)
        response = files_api.client.create_file_api(request=request)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.string.field_with_too_long_value_response(
            input_field=alias, input_value=value, actual=response_data, max_length=max_length
        )
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_create_file_unauthorized_user(self, unauthorized_files_client: FilesClient, files_api: FilesApi):
        request = CreateFileRequestSchema(upload_file=TestDataFiles.IMAGE_1)
        response = unauthorized_files_client.create_file_api(request=request)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.errors.not_authenticated_response(actual=response_data)
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
