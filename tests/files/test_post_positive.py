from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.files.api import FilesApi
from api_course.files.schema.request import CreateFileRequestSchema
from api_course.files.schema.response import GetFileResponseSchema
from testdata.files.files import TestDataFiles
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.post
@pytest.mark.files
@pytest.mark.regression
@allure.epic(AllureEpic.FILES)
@allure.parent_suite(AllureEpic.FILES)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestFilesPostPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.CREATING + TitleEntity.A_FILE + TitleCheck.WITH_CORRECT_DATA)
    def test_create_file_with_correct_data(self, files_api: FilesApi):
        request = CreateFileRequestSchema(upload_file=TestDataFiles.IMAGE_1)
        response = files_api.client.create_file_api(request=request)
        files_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetFileResponseSchema.model_validate_json(json_data=response.text)
        files_api.assertions.create_file_response(request, response_data)
        files_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
        files_api.assertions.file_found(file_id=response_data.file.id, client=files_api.client)
