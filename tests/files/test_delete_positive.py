from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.files.api import CreateFileData, FilesApi
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.delete
@pytest.mark.files
@pytest.mark.regression
@allure.epic(AllureEpic.FILES)
@allure.parent_suite(AllureEpic.FILES)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestFilesDeletePositive:
    @allure.severity(Severity.NORMAL)
    @allure.title(TitleAction.DELETING + TitleEntity.A_FILE + TitleCheck.WITH_CORRECT_DATA)
    def test_delete_file_with_correct_data(self, files_api: FilesApi, function_file: CreateFileData):
        response = files_api.client.delete_file_api(function_file.id)
        files_api.assertions.status_code(response.status_code, HTTPStatus.OK)
        files_api.assertions.file_not_found(file_id=function_file.id, client=files_api.client)
