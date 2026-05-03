from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi, CreateCourseData
from api_course.courses.client import CoursesClient
from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from testdata.fields.alias import FieldsAlias
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.DELETING + TitleEntity.A_COURSE + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.delete
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestCoursesDeleteNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_delete_course_with_empty_course_id(self, courses_api: CoursesApi):
        course_id = ''
        response = courses_api.client.delete_course_api(course_id=course_id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_delete_course_with_incorrect_course_id(self, courses_api: CoursesApi):
        course_id = 'incorrect-course-id'
        response = courses_api.client.delete_course_api(course_id=course_id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.COURSE_ID_PATH, input_value=course_id, actual=response_data
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + FieldsAlias.COURSE_ID_PATH)
    def test_delete_course_with_nonexistent_course_id(self, courses_api: CoursesApi):
        course_id = fake.uuid4()
        response = courses_api.client.delete_course_api(course_id=course_id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.course_not_found_response(actual=response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_delete_course_unauthorized_user(
        self, unauthorized_courses_client: CoursesClient, function_course: CreateCourseData, courses_api: CoursesApi
    ):
        response = unauthorized_courses_client.delete_course_api(course_id=function_course.id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.errors.not_authenticated_response(actual=response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
