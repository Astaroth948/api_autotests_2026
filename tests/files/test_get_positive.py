from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.files.api import CreateFileData, FilesApi
from api_course.files.schema.response import GetFileResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.get
@pytest.mark.files
@pytest.mark.regression
@allure.epic(AllureEpic.FILES)
@allure.parent_suite(AllureEpic.FILES)
@allure.feature(HttpMethod.GET)
@allure.suite(HttpMethod.GET)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestFilesGetPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.GETTING + TitleEntity.A_FILE + TitleCheck.WITH_CORRECT_DATA)
    def test_get_file_with_correct_data(self, files_api: FilesApi, function_file: CreateFileData):
        response = files_api.client.get_file_api(function_file.id)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetFileResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.get_file_response(
            get_file_response=response_data, create_file_response=function_file.response
        )
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
