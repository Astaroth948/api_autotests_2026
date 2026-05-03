from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.authentication.api import AuthenticationApi
from api_course.authentication.schema.request import LoginRequestSchema, RefreshRequestSchema
from api_course.authentication.schema.response import LoginResponseSchema
from api_course.users.api import CreateUserData
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.post
@pytest.mark.regression
@pytest.mark.authentication
@allure.epic(AllureEpic.AUTHENTICATION)
@allure.parent_suite(AllureEpic.AUTHENTICATION)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestAuthenticationPostPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.AUTHORIZATION + TitleCheck.WITH_CORRECT_DATA)
    def test_login_with_correct_data(self, authentication_api: AuthenticationApi, function_user: CreateUserData):
        request = LoginRequestSchema(email=function_user.email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = LoginResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.login_response(response=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TitleAction.UPDATING + TitleEntity.A_AUTH_TOKEN + TitleCheck.WITH_CORRECT_DATA)
    def test_refresh_token_with_correct_data(
        self, authentication_api: AuthenticationApi, function_login: LoginResponseSchema
    ):
        request = RefreshRequestSchema(refresh_token=function_login.token.refresh_token)
        response = authentication_api.client.refresh_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = LoginResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.refresh_token_response(
            refresh_token_response=response_data, login_response=function_login, refresh_token_request=request
        )
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
