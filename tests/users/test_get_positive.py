from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.users.api import CreateUserData, UsersApi
from api_course.users.schema.response import GetUserResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.get
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.GET)
@allure.suite(HttpMethod.GET)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestUsersGetPositive:
    @allure.severity(Severity.CRITICAL)
    @allure.title(TitleAction.GETTING + TitleEntity.A_USER + TitleCheck.WITH_CORRECT_DATA)
    def test_get_user_with_correct_data(self, function_user: CreateUserData, private_users_api: UsersApi):
        response = private_users_api.client.get_user_api(user_id=function_user.id)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetUserResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.get_user_response(
            get_user_response=response_data, create_user_response=function_user.response
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TitleAction.GETTING + TitleEntity.A_CURRENT_USER + TitleCheck.WITH_CORRECT_DATA)
    def test_get_user_me_with_correct_data(self, function_user: CreateUserData, private_users_api: UsersApi):
        response = private_users_api.client.get_user_me_api()
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetUserResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.get_user_response(
            get_user_response=response_data, create_user_response=function_user.response
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
