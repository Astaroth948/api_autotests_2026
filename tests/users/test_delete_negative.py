from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.users.api import CreateUserData, UsersApi
from api_course.users.private_client import PrivateUsersClient
from testdata.fields.alias import FieldsAlias
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.DELETING + TitleEntity.A_USER + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.delete
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestUsersDeleteNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + FieldsAlias.USER_ID_PATH)
    def test_delete_user_with_empty_user_id(self, private_users_api: UsersApi):
        user_id = ''
        response = private_users_api.client.delete_user_api(user_id=user_id)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + FieldsAlias.USER_ID_PATH)
    def test_delete_user_with_incorrect_user_id(self, private_users_api: UsersApi):
        user_id = 'incorrect-user-id'
        response = private_users_api.client.delete_user_api(user_id=user_id)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.USER_ID_PATH, input_value=user_id, actual=response_data
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_delete_user_unauthorized_user(
        self,
        unauthorized_users_client: PrivateUsersClient,
        function_create_user: CreateUserData,
        private_users_api: UsersApi,
    ):
        response = unauthorized_users_client.delete_user_api(user_id=function_create_user.id)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.errors.not_authenticated_response(actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.issue(url="https://example.jira/API-111", name="API-111")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + FieldsAlias.USER_ID_PATH + TitleAction.DEMO)
    def test_delete_user_with_nonexistent_user_id(self, private_users_api: UsersApi):
        user_id = fake.uuid4()
        response = private_users_api.client.delete_user_api(user_id=user_id)
        private_users_api.assertions.status_code(response.status_code, HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
