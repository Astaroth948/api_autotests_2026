from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import ValidationErrorResponseSchema
from api_course.users.api import CreateUserData, UsersApi
from api_course.users.schema.request import IncorrectUpdateUserRequestSchema
from testdata.fields.length import FieldsLength
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import CheckEmail, HttpMethod, TitleAction, TitleCheck, TitleEntity

TITLE = TitleAction.UPDATING + TitleEntity.A_USER + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.patch
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.PATCH)
@allure.suite(HttpMethod.PATCH)
@allure.story(AllureStory.VALIDATE_EMAIL)
@allure.sub_suite(AllureStory.VALIDATE_EMAIL)
class TestUsersPatchValidateEmail:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_LOGIN)
    @pytest.mark.parametrize("email", ["@", "@example.com"])
    def test_update_user_with_incorrect_email_without_login(
        self, email: str, private_users_api: UsersApi, function_user: CreateUserData
    ):
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.without_login_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_DOMAIN)
    def test_update_user_with_incorrect_email_without_domain(
        self, private_users_api: UsersApi, function_user: CreateUserData
    ):
        email = "example@"
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.without_domain_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.TOO_LONG_LOGIN)
    def test_update_user_with_too_long_login_email_response(
        self, private_users_api: UsersApi, function_user: CreateUserData
    ):
        email = "f" * (FieldsLength.MAX_EMAIL_LOGIN + 1) + "@gmail.com"
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.too_long_login_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.TOO_LONG_SUBDOMAIN)
    @pytest.mark.parametrize(
        "subdomain",
        [
            f'{"a" * (FieldsLength.MAX_EMAIL_SUBDOMAIN + 1)}.com',
            f'c.{"a" * (FieldsLength.MAX_EMAIL_SUBDOMAIN + 1)}',
            f'c.{"a" * (FieldsLength.MAX_EMAIL_SUBDOMAIN + 2)}.{"b" * (FieldsLength.MAX_EMAIL_SUBDOMAIN + 3)}.com',
        ],
    )
    def test_update_user_with_too_long_subdomain_email_response(
        self, subdomain: str, private_users_api: UsersApi, function_user: CreateUserData
    ):
        email = "example@" + subdomain
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.too_long_subdomain_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.TOO_LONG_DOMAIN)
    def test_update_user_with_too_long_domain_email_response(
        self, private_users_api: UsersApi, function_user: CreateUserData
    ):
        email = "example@" + f'{"g" * FieldsLength.MAX_EMAIL_SUBDOMAIN}.' * 4 + "com"
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.too_long_domain_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.TOO_LONG_EMAIL)
    def test_update_user_with_too_long_email_response(self, private_users_api: UsersApi, function_user: CreateUserData):
        email = "f" * FieldsLength.MAX_EMAIL_LOGIN + "@" + f'{"g" * FieldsLength.MAX_EMAIL_SUBDOMAIN}.' * 3 + "com"
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.too_long_email_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_DELIMITER_AT)
    @pytest.mark.parametrize(
        "email",
        ["", "gmail", "gmail.com", "qwerty:gmail.com", "qwerty&gmail.com", "qwerty*gmail.com", "qwerty/gmail.com"],
    )
    def test_update_user_with_incorrect_email_without_delimiter_at_response(
        self, email: str, private_users_api: UsersApi, function_user: CreateUserData
    ):
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.without_delimiter_at_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_DELIMITER_DOMAIN)
    @pytest.mark.parametrize("email", ["example@gmail", "example@gmailcom"])
    def test_update_user_with_incorrect_email_without_delimiter_domain_response(
        self, email: str, private_users_api: UsersApi, function_user: CreateUserData
    ):
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.without_delimiter_domain_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITH_INCORRECT_DELIMITER_DOMAIN)
    @pytest.mark.parametrize("delimiter", [",", ":", "%", "&", "?", "*", "@"])
    def test_update_user_with_incorrect_email_domain_delimiter_response(
        self, delimiter: str, private_users_api: UsersApi, function_user: CreateUserData
    ):
        email = f"example@gmail{delimiter}com"
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.incorrect_domain_delimiter_response(
            input_value=email, delimiter=delimiter, actual=response_data
        )
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITH_DOUBLE_DELIMITER_DOMAIN)
    @pytest.mark.parametrize("delimiter", ["..", "...", "...."])
    def test_update_user_with_double_domain_delimiter_response(
        self, delimiter: str, private_users_api: UsersApi, function_user: CreateUserData
    ):
        email = f"example@gmail{delimiter}com"
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.double_domain_delimiter_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.DOMAIN_WITHOUT_SLD)
    def test_update_user_with_incorrect_email_domain_without_sld(
        self, private_users_api: UsersApi, function_user: CreateUserData
    ):
        email = "example@.com"
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.domain_without_sld_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.DOMAIN_WITHOUT_TLD)
    @pytest.mark.parametrize("email", ["example@.", "example@gmail."])
    def test_update_user_with_incorrect_email_domain_without_tld(
        self, email: str, private_users_api: UsersApi, function_user: CreateUserData
    ):
        request = IncorrectUpdateUserRequestSchema(email=email)
        response = private_users_api.client.update_user_api(user_id=function_user.id, request=request)
        private_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        private_users_api.assertions.email.domain_without_tld_response(input_value=email, actual=response_data)
        private_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
