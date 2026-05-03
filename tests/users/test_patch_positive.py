from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.users.api import CreateUserData, UsersApi
from api_course.users.schema.request import UpdateUserRequestSchema
from api_course.users.schema.response import GetUserResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity

TITLE = TitleAction.UPDATING + TitleEntity.A_USER + TitleCheck.WITH_CORRECT_DATA


@pytest.mark.patch
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.PATCH)
@allure.suite(HttpMethod.PATCH)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestUsersPatchPositive:
    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleCheck.ALL_FIELDS)
    def test_update_user_with_all_fields(self, function_user: CreateUserData, private_users_api: UsersApi):
        request = UpdateUserRequestSchema()
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetUserResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.update_user_response(request, response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleCheck.OPTIONAL_FIELDS)
    @pytest.mark.parametrize("optional_field", ["email", "last_name", "first_name", "middle_name"])
    def test_update_user_with_optional_fields(
        self, optional_field: str, function_user: CreateUserData, private_users_api: UsersApi
    ):
        request_dict = {"email": None, "last_name": None, "first_name": None, "middle_name": None}
        request_dict.pop(optional_field)
        request = UpdateUserRequestSchema(**request_dict)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetUserResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.update_user_response(request, response_data, function_user.response)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
