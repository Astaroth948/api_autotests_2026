from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import InternalErrorResponseSchema
from api_course.users.api import CreateUserData, UsersApi
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.delete
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestUsersDeletePositive:
    @allure.severity(Severity.CRITICAL)
    @allure.title(TitleAction.DELETING + TitleEntity.A_USER + TitleCheck.WITH_CORRECT_DATA)
    def test_delete_user_with_correct_data(self, private_users_api: UsersApi, function_create_user: CreateUserData):
        response = private_users_api.client.delete_user_api(user_id=function_create_user.id)
        private_users_api.assertions.status_code(response.status_code, HTTPStatus.OK)
        private_users_api.assertions.user_not_found(user_id=function_create_user.id, client=private_users_api.client)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TitleAction.DELETING + TitleEntity.A_CURRENT_USER + TitleCheck.WITH_CORRECT_DATA)
    def test_delete_current_user(self, function_user: CreateUserData, private_users_api: UsersApi):
        delete_response = private_users_api.client.delete_user_api(user_id=function_user.id)
        private_users_api.assertions.status_code(delete_response.status_code, HTTPStatus.OK)

        get_response = private_users_api.client.get_user_api(user_id=function_user.id)
        private_users_api.assertions.status_code(get_response.status_code, HTTPStatus.UNAUTHORIZED)

        get_response_data = InternalErrorResponseSchema.model_validate_json(get_response.text)
        private_users_api.assertions.invalid_authentication_token_response(get_response_data)
        private_users_api.assertions.validate_response_json_schema(get_response, get_response_data)
