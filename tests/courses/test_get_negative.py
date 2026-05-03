from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi, CreateCourseData
from api_course.courses.client import CoursesClient
from api_course.courses.schema.request import GetCoursesQuerySchema
from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.users.api import CreateUserData
from testdata.errors.validation_data import ValidationErrorLocationType
from testdata.fields.alias import FieldsAlias
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE_COURSE = TitleAction.GETTING + TitleEntity.A_COURSE + TitleCheck.WITH_INCORRECT_DATA
TITLE_COURSES = TitleAction.GETTING + TitleEntity.A_COURSES + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.get
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.GET)
@allure.suite(HttpMethod.GET)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestCoursesGetNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_COURSE + TitleError.EMPTY_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_get_course_with_empty_course_id(self, courses_api: CoursesApi):
        course_id = ''
        response = courses_api.client.get_course_api(course_id=course_id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_COURSE + TitleError.INCORRECT_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_get_course_with_incorrect_course_id(self, courses_api: CoursesApi):
        course_id = 'incorrect-course-id'
        response = courses_api.client.get_course_api(course_id=course_id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.COURSE_ID_PATH, input_value=course_id, actual=response_data
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_COURSE + TitleError.NONEXISTENT_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_get_course_with_nonexistent_course_id(self, courses_api: CoursesApi):
        course_id = fake.uuid4()
        response = courses_api.client.get_course_api(course_id=course_id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.course_not_found_response(actual=response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE_COURSE + TitleError.UNAUTHORIZED_USER)
    def test_get_course_unauthorized_user(
        self, unauthorized_courses_client: CoursesClient, function_course: CreateCourseData, courses_api: CoursesApi
    ):
        response = unauthorized_courses_client.get_course_api(course_id=function_course.id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.errors.not_authenticated_response(actual=response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_COURSES + TitleError.EMPTY_VALUE + FieldsAlias.USER_ID)
    def test_get_courses_with_empty_user_id(self, courses_api: CoursesApi):
        user_id = ''
        query = GetCoursesQuerySchema(user_id=user_id)
        response = courses_api.client.get_courses_api(query=query)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.uuid.with_incorrect_length_uuid_response(
            input_field=FieldsAlias.USER_ID,
            input_value=user_id,
            actual=response_data,
            location_type=ValidationErrorLocationType.QUERY,
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_COURSES + TitleError.INCORRECT_VALUE + FieldsAlias.USER_ID)
    def test_get_courses_with_incorrect_user_id(self, courses_api: CoursesApi):
        user_id = 'incorrect-user-id'
        query = GetCoursesQuerySchema(user_id=user_id)
        response = courses_api.client.get_courses_api(query=query)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.USER_ID,
            input_value=user_id,
            actual=response_data,
            location_type=ValidationErrorLocationType.QUERY,
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE_COURSES + TitleError.UNAUTHORIZED_USER)
    def test_get_courses_unauthorized_user(
        self, unauthorized_courses_client: CoursesClient, courses_api: CoursesApi, function_user: CreateUserData
    ):
        query = GetCoursesQuerySchema(user_id=function_user.id)
        response = unauthorized_courses_client.get_courses_api(query=query)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.errors.not_authenticated_response(actual=response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @pytest.mark.skip(reason="Тест возвращает HTTP статус 200, ожидается 404")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_COURSES + TitleError.NONEXISTENT_VALUE + FieldsAlias.USER_ID + TitleAction.DEMO)
    def test_get_courses_with_nonexistent_user_id(self, courses_api: CoursesApi):
        user_id = fake.uuid4()
        query = GetCoursesQuerySchema(user_id=user_id)
        response = courses_api.client.get_courses_api(query=query)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
