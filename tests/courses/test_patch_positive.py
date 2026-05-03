from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi, CreateCourseData
from api_course.courses.schema.request import UpdateCourseRequestSchema
from api_course.courses.schema.response import GetCourseResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity

TITLE = TitleAction.UPDATING + TitleEntity.A_COURSE + TitleCheck.WITH_CORRECT_DATA


@pytest.mark.patch
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.PATCH)
@allure.suite(HttpMethod.PATCH)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestCoursesPatchPositive:
    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleCheck.ALL_FIELDS)
    def test_update_course_with_all_fields(self, courses_api: CoursesApi, function_course: CreateCourseData):
        request = UpdateCourseRequestSchema()
        response = courses_api.client.update_course_api(function_course.id, request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetCourseResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.update_course_response(request, response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleCheck.OPTIONAL_FIELDS)
    @pytest.mark.parametrize("optional_field", ["title", "max_score", "min_score", "description", "estimated_time"])
    def test_update_course_with_optional_fields(
        self, optional_field: str, courses_api: CoursesApi, function_course: CreateCourseData
    ):
        request_dict = {
            "title": None,
            "max_score": None,
            "min_score": None,
            "description": None,
            "estimated_time": None,
        }
        request_dict.pop(optional_field)
        request = UpdateCourseRequestSchema(**request_dict)
        response = courses_api.client.update_course_api(function_course.id, request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetCourseResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.update_course_response(request, response_data, function_course.response)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
