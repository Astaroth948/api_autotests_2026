from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi, CreateCourseData
from api_course.courses.client import CoursesClient
from api_course.courses.schema.request import IncorrectUpdateCourseRequestSchema, UpdateCourseRequestSchema
from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.UPDATING + TitleEntity.A_COURSE + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.patch
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.PATCH)
@allure.suite(HttpMethod.PATCH)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestCoursesPatchNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_update_course_with_empty_course_id(self, courses_api: CoursesApi):
        course_id = ''
        request = UpdateCourseRequestSchema()
        response = courses_api.client.update_course_api(course_id=course_id, request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_update_course_with_incorrect_course_id(self, courses_api: CoursesApi):
        course_id = 'incorrect-course-id'
        request = UpdateCourseRequestSchema()
        response = courses_api.client.update_course_api(course_id=course_id, request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.COURSE_ID_PATH, input_value=course_id, actual=response_data
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + FieldsAlias.COURSE_ID_PATH + TitleAction.DEMO)
    def test_update_course_with_nonexistent_course_id(self, courses_api: CoursesApi):
        course_id = fake.uuid4()
        request = UpdateCourseRequestSchema()
        response = courses_api.client.update_course_api(course_id=course_id, request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_update_course_unauthorized_user(
        self, unauthorized_courses_client: CoursesClient, function_course: CreateCourseData, courses_api: CoursesApi
    ):
        request = UpdateCourseRequestSchema()
        response = unauthorized_courses_client.update_course_api(course_id=function_course.id, request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.errors.not_authenticated_response(actual=response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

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
    def test_update_course_with_too_short_fields(
        self, field: str, alias: str, min_length: int, courses_api: CoursesApi, function_course: CreateCourseData
    ):
        value = ""
        request = IncorrectUpdateCourseRequestSchema(**{field: value})
        response = courses_api.client.update_course_api(course_id=function_course.id, request=request)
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
    def test_update_course_with_too_long_fields(
        self, field: str, alias: str, max_length: int, courses_api: CoursesApi, function_course: CreateCourseData
    ):
        value = "f" * (max_length + 1)
        request = IncorrectUpdateCourseRequestSchema(**{field: value})
        response = courses_api.client.update_course_api(course_id=function_course.id, request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.string.field_with_too_long_value_response(
            input_field=alias, input_value=value, actual=response_data, max_length=max_length
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
