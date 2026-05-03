from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.authentication.api import AuthenticationApi
from api_course.authentication.schema.request import IncorrectEmailLoginRequestSchema
from api_course.errors.schema.response import ValidationErrorResponseSchema
from api_course.users.api import CreateUserData
from testdata.fields.length import FieldsLength
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import CheckEmail, HttpMethod, TitleAction, TitleCheck

TITLE = TitleAction.AUTHORIZATION + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.post
@pytest.mark.regression
@pytest.mark.authentication
@allure.epic(AllureEpic.AUTHENTICATION)
@allure.parent_suite(AllureEpic.AUTHENTICATION)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.VALIDATE_EMAIL)
@allure.sub_suite(AllureStory.VALIDATE_EMAIL)
class TestAuthenticationPostValidateEmail:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_LOGIN)
    @pytest.mark.parametrize("email", ["@", "@example.com"])
    def test_login_incorrect_email_without_login(
        self, email: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.without_login_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_DOMAIN)
    def test_login_incorrect_email_without_domain(
        self, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        email = "example@"
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.without_domain_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.TOO_LONG_LOGIN)
    def test_login_too_long_login_email_response(
        self, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        email = "f" * (FieldsLength.MAX_EMAIL_LOGIN + 1) + "@gmail.com"
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.too_long_login_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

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
    def test_login_too_long_subdomain_email_response(
        self, subdomain: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        email = "example@" + subdomain
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.too_long_subdomain_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.TOO_LONG_DOMAIN)
    def test_login_too_long_domain_email_response(
        self, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        email = "example@" + f'{"g" * FieldsLength.MAX_EMAIL_SUBDOMAIN}.' * 4 + "com"
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.too_long_domain_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.TOO_LONG_EMAIL)
    def test_login_too_long_email_response(self, authentication_api: AuthenticationApi, function_user: CreateUserData):
        email = "f" * FieldsLength.MAX_EMAIL_LOGIN + "@" + f'{"g" * FieldsLength.MAX_EMAIL_SUBDOMAIN}.' * 3 + "com"
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.too_long_email_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_DELIMITER_AT)
    @pytest.mark.parametrize(
        "email",
        ["", "gmail", "gmail.com", "qwerty:gmail.com", "qwerty&gmail.com", "qwerty*gmail.com", "qwerty/gmail.com"],
    )
    def test_login_incorrect_email_without_delimiter_at_response(
        self, email: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.without_delimiter_at_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITHOUT_DELIMITER_DOMAIN)
    @pytest.mark.parametrize("email", ["example@gmail", "example@gmailcom"])
    def test_login_incorrect_email_without_delimiter_domain_response(
        self, email: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.without_delimiter_domain_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.issue(url="https://example.jira/API-115", name="API-115")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITH_INCORRECT_DELIMITER_DOMAIN + TitleAction.DEMO)
    @pytest.mark.parametrize("delimiter", [",", ":", "%", "&", "?", "*", "@"])
    def test_login_incorrect_email_domain_delimiter_response(
        self, delimiter: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        email = f"example@gmail{delimiter}com"
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.incorrect_domain_delimiter_response(
            input_value=email, delimiter=delimiter, actual=response_data
        )
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.WITH_DOUBLE_DELIMITER_DOMAIN)
    @pytest.mark.parametrize("delimiter", ["..", "...", "...."])
    def test_login_double_domain_delimiter_response(
        self, delimiter: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        email = f"example@gmail{delimiter}com"
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.double_domain_delimiter_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.DOMAIN_WITHOUT_SLD)
    def test_login_incorrect_email_domain_without_sld(
        self, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        email = "example@.com"
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.domain_without_sld_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + CheckEmail.DOMAIN_WITHOUT_TLD)
    @pytest.mark.parametrize("email", ["example@.", "example@gmail."])
    def test_login_incorrect_email_domain_without_tld(
        self, email: str, authentication_api: AuthenticationApi, function_user: CreateUserData
    ):
        request = IncorrectEmailLoginRequestSchema(email=email, password=function_user.password)
        response = authentication_api.client.login_api(request=request)
        authentication_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        authentication_api.assertions.email.domain_without_tld_response(input_value=email, actual=response_data)
        authentication_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
