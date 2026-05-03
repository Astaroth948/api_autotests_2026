from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.users.api import CreateUserData, UsersApi
from api_course.users.private_client import PrivateUsersClient
from api_course.users.schema.request import (
    IncorrectCreateUserRequestSchema,
    IncorrectUpdateUserRequestSchema,
    UpdateUserRequestSchema,
)
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import CheckEmail, HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.UPDATING + TitleEntity.A_USER + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.patch
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.PATCH)
@allure.suite(HttpMethod.PATCH)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestUsersPatchNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_SHORT_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, min_length",
        [
            ("last_name", FieldsAlias.LAST_NAME, FieldsLength.MIN_LAST_NAME),
            ("first_name", FieldsAlias.FIRST_NAME, FieldsLength.MIN_FIRST_NAME),
            ("middle_name", FieldsAlias.MIDDLE_NAME, FieldsLength.MIN_MIDDLE_NAME),
        ],
    )
    def test_update_user_with_too_short_fields(
        self, field: str, alias: str, min_length: int, private_users_api: UsersApi, function_user: CreateUserData
    ):
        value = ""
        request = IncorrectUpdateUserRequestSchema(**{field: value})
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.string.field_with_too_short_value_response(
            input_field=alias, input_value=value, actual=response_data, min_length=min_length
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_LONG_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, max_length",
        [
            ("last_name", FieldsAlias.LAST_NAME, FieldsLength.MAX_LAST_NAME),
            ("first_name", FieldsAlias.FIRST_NAME, FieldsLength.MAX_FIRST_NAME),
            ("middle_name", FieldsAlias.MIDDLE_NAME, FieldsLength.MAX_MIDDLE_NAME),
        ],
    )
    def test_update_user_with_too_long_fields(
        self, field: str, alias: str, max_length: int, private_users_api: UsersApi, function_user: CreateUserData
    ):
        value = "f" * (max_length + 1)
        request = IncorrectUpdateUserRequestSchema(**{field: value})
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.string.field_with_too_long_value_response(
            input_field=alias, input_value=value, actual=response_data, max_length=max_length
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + FieldsAlias.USER_ID_PATH)
    def test_update_user_with_empty_user_id(self, private_users_api: UsersApi):
        user_id = ''
        request = UpdateUserRequestSchema()
        response = private_users_api.client.update_user_api(user_id=user_id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + FieldsAlias.USER_ID_PATH)
    def test_update_user_with_incorrect_user_id(self, private_users_api: UsersApi):
        user_id = 'incorrect-user-id'
        request = UpdateUserRequestSchema()
        response = private_users_api.client.update_user_api(user_id=user_id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.USER_ID_PATH, input_value=user_id, actual=response_data
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.issue(url="https://example.jira/API-112", name="API-112")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + FieldsAlias.USER_ID_PATH + TitleAction.DEMO)
    def test_update_user_with_nonexistent_user_id(self, private_users_api: UsersApi):
        user_id = fake.uuid4()
        request = UpdateUserRequestSchema()
        response = private_users_api.client.update_user_api(user_id=user_id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.user_not_found_response(actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_update_user_unauthorized_user(
        self,
        unauthorized_users_client: PrivateUsersClient,
        function_create_user: CreateUserData,
        private_users_api: UsersApi,
    ):
        request = UpdateUserRequestSchema()
        response = unauthorized_users_client.update_user_api(user_id=function_create_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.errors.not_authenticated_response(actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.ALREADY_EXISTS)
    def test_update_user_with_email_already_exists(
        self, private_users_api: UsersApi, function_user: CreateUserData, function_create_user: CreateUserData
    ):
        request = IncorrectCreateUserRequestSchema(email=function_user.email)
        response = private_users_api.client.update_user_api(user_id=function_create_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.FORBIDDEN)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.errors.email_already_exists_response(
            actual=response_data, email=function_user.email
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
