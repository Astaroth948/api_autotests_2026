from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi
from api_course.courses.client import CoursesClient
from api_course.courses.schema.request import CreateCourseRequestSchema, IncorrectCreateCourseRequestSchema
from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.files.api import CreateFileData
from api_course.users.api import CreateUserData
from testdata.errors.validation_data import ValidationErrorLocationType
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.CREATING + TitleEntity.A_COURSE + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.post
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestCoursesPostNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_SHORT_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, min_length",
        [
            ("title", FieldsAlias.TITLE, FieldsLength.MIN_TITLE),
            ("description", FieldsAlias.DESCRIPTION, FieldsLength.MIN_DESCRIPTION),
            ("estimated_time", FieldsAlias.ESTIMATED_TIME, FieldsLength.MIN_ESTIMATED_TIME),
        ],
    )
    def test_create_course_with_too_short_fields(
        self,
        field: str,
        alias: str,
        min_length: int,
        courses_api: CoursesApi,
        function_user: CreateUserData,
        function_file: CreateFileData,
    ):
        value = ""
        request = IncorrectCreateCourseRequestSchema(
            **{field: value}, preview_file_id=function_file.id, created_by_user_id=function_user.id
        )
        response = courses_api.client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.string.field_with_too_short_value_response(
            input_field=alias, input_value=value, actual=response_data, min_length=min_length
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_LONG_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, max_length",
        [
            ("title", FieldsAlias.TITLE, FieldsLength.MAX_TITLE),
            ("estimated_time", FieldsAlias.ESTIMATED_TIME, FieldsLength.MAX_ESTIMATED_TIME),
        ],
    )
    def test_create_course_with_too_long_fields(
        self,
        field: str,
        alias: str,
        max_length: int,
        courses_api: CoursesApi,
        function_user: CreateUserData,
        function_file: CreateFileData,
    ):
        value = "f" * (max_length + 1)
        request = IncorrectCreateCourseRequestSchema(
            **{field: value}, preview_file_id=function_file.id, created_by_user_id=function_user.id
        )
        response = courses_api.client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.string.field_with_too_long_value_response(
            input_field=alias, input_value=value, actual=response_data, max_length=max_length
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias",
        [("created_by_user_id", FieldsAlias.CREATED_BY_USER_ID), ("preview_file_id", FieldsAlias.PREVIEW_FILE_ID)],
    )
    def test_create_course_with_empty_id(
        self,
        field: str,
        alias: str,
        courses_api: CoursesApi,
        function_user: CreateUserData,
        function_file: CreateFileData,
    ):
        value = ""
        request_dict = {"preview_file_id": function_file.id, "created_by_user_id": function_user.id}
        request_dict[field] = value
        request = IncorrectCreateCourseRequestSchema(**request_dict)
        response = courses_api.client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.uuid.with_incorrect_length_uuid_response(
            input_field=alias, input_value=value, actual=response_data, location_type=ValidationErrorLocationType.BODY
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.issue(url="https://example.jira/API-114", name="API-114")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + "{alias}" + TitleAction.DEMO)
    @pytest.mark.parametrize(
        "field, alias",
        [("created_by_user_id", FieldsAlias.CREATED_BY_USER_ID), ("preview_file_id", FieldsAlias.PREVIEW_FILE_ID)],
    )
    def test_create_course_with_incorrect_id(
        self,
        field: str,
        alias: str,
        courses_api: CoursesApi,
        function_user: CreateUserData,
        function_file: CreateFileData,
    ):
        value = "incorrect-id"
        request_dict = {"preview_file_id": function_file.id, "created_by_user_id": function_user.id}
        request_dict[field] = value
        request = IncorrectCreateCourseRequestSchema(**request_dict)
        response = courses_api.client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=alias, input_value=value, actual=response_data, location_type=ValidationErrorLocationType.BODY
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + "{alias}" + TitleAction.DEMO)
    @pytest.mark.parametrize(
        "field, alias",
        [("created_by_user_id", FieldsAlias.CREATED_BY_USER_ID), ("preview_file_id", FieldsAlias.PREVIEW_FILE_ID)],
    )
    def test_create_course_with_nonexistent_id(
        self,
        field: str,
        alias: str,
        courses_api: CoursesApi,
        function_user: CreateUserData,
        function_file: CreateFileData,
    ):
        value = fake.uuid4()
        request_dict = {"preview_file_id": function_file.id, "created_by_user_id": function_user.id}
        request_dict[field] = value
        request = IncorrectCreateCourseRequestSchema(**request_dict)
        response = courses_api.client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)
        courses_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=alias, input_value=value, actual=response_data, location_type=ValidationErrorLocationType.BODY
        )
        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_create_course_unauthorized_user(
        self,
        unauthorized_courses_client: CoursesClient,
        courses_api: CoursesApi,
        function_user: CreateUserData,
        function_file: CreateFileData,
    ):
        request = CreateCourseRequestSchema(preview_file_id=function_file.id, created_by_user_id=function_user.id)
        response = unauthorized_courses_client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.errors.not_authenticated_response(actual=response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
