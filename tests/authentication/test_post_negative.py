from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.authentication.api import AuthenticationApi
from api_course.authentication.schema.request import LoginRequestSchema
from api_course.errors.schema.response import InternalErrorResponseSchema
from api_course.users.api import CreateUserData
from testdata.fields.alias import FieldsAlias
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck


@pytest.mark.post
@pytest.mark.regression
@pytest.mark.authentication
@allure.epic(AllureEpic.AUTHENTICATION)
@allure.parent_suite(AllureEpic.AUTHENTICATION)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestAuthenticationPostNegative:
    # TODO Ломает распараллеливание через xdist
    # @allure.severity(Severity.NORMAL)
    # @allure.title(
    #     TitleAction.UPDATING + TitleEntity.A_AUTH_TOKEN + TitleCheck.WITH_INCORRECT_DATA + FieldsAlias.REFRESH_TOKEN
    # )
    # @pytest.mark.parametrize("refresh_token", ["", "invalid-token", fake.uuid4()])
    # def test_refresh_invalid_token(self, refresh_token: str, authentication_api: AuthenticationApi):
    #     request = RefreshRequestSchema(refresh_token=refresh_token)
    #     response = authentication_api.client.refresh_api(request=request)
    #     authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

    #     response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
    #     authentication_api.assertions.incorrect_refresh_token_response(actual=response_data)
    #     authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TitleAction.AUTHORIZATION + TitleCheck.WITH_INCORRECT_DATA + FieldsAlias.PASSWORD)
    @pytest.mark.parametrize("password", ["", "incorrect-password"])
    def test_login_with_incorrect_password(
        self, password: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        request = LoginRequestSchema(email=function_user.email, password=password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.incorrect_credentials_response(actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
