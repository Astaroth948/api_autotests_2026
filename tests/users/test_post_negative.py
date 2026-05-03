from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.users.api import CreateUserData, UsersApi
from api_course.users.schema.request import IncorrectCreateUserRequestSchema
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import CheckEmail, HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError

TITLE = TitleAction.CREATING + TitleEntity.A_USER + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.post
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestUsersPostNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_SHORT_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, min_length",
        [
            ("password", FieldsAlias.PASSWORD, FieldsLength.MIN_PASSWORD),
            ("last_name", FieldsAlias.LAST_NAME, FieldsLength.MIN_LAST_NAME),
            ("first_name", FieldsAlias.FIRST_NAME, FieldsLength.MIN_FIRST_NAME),
            ("middle_name", FieldsAlias.MIDDLE_NAME, FieldsLength.MIN_MIDDLE_NAME),
        ],
    )
    def test_create_user_with_too_short_fields(
        self, field: str, alias: str, min_length: int, public_users_api: UsersApi
    ):
        value = ""
        request = IncorrectCreateUserRequestSchema(**{field: value})
        response = public_users_api.client.create_user_api(request=request)
        public_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        public_users_api.assertions.string.field_with_too_short_value_response(
            input_field=alias, input_value=value, actual=response_data, min_length=min_length
        )
        public_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_LONG_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, max_length",
        [
            ("password", FieldsAlias.PASSWORD, FieldsLength.MAX_PASSWORD),
            ("last_name", FieldsAlias.LAST_NAME, FieldsLength.MAX_LAST_NAME),
            ("first_name", FieldsAlias.FIRST_NAME, FieldsLength.MAX_FIRST_NAME),
            ("middle_name", FieldsAlias.MIDDLE_NAME, FieldsLength.MAX_MIDDLE_NAME),
        ],
    )
    def test_create_user_with_too_long_fields(
        self, field: str, alias: str, max_length: int, public_users_api: UsersApi
    ):
        value = "f" * (max_length + 1)
        request = IncorrectCreateUserRequestSchema(**{field: value})
        response = public_users_api.client.create_user_api(request=request)
        public_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        public_users_api.assertions.string.field_with_too_long_value_response(
            input_field=alias, input_value=value, actual=response_data, max_length=max_length
        )
        public_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.ALREADY_EXISTS)
    def test_create_user_with_email_already_exists(self, public_users_api: UsersApi, function_user: CreateUserData):
        request = IncorrectCreateUserRequestSchema(email=function_user.email)
        response = public_users_api.client.create_user_api(request=request)
        public_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.FORBIDDEN)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        public_users_api.assertions.errors.email_already_exists_response(
            actual=response_data, email=function_user.email
        )
        public_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
