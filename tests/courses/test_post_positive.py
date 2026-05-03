from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi
from api_course.courses.schema.request import CreateCourseRequestSchema
from api_course.courses.schema.response import GetCourseResponseSchema
from api_course.files.api import CreateFileData
from api_course.users.api import CreateUserData
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity

TITLE = TitleAction.CREATING + TitleEntity.A_COURSE + TitleCheck.WITH_CORRECT_DATA


@pytest.mark.post
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestCoursesPostPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TITLE + TitleCheck.ALL_FIELDS)
    def test_create_course_with_all_fields(
        self, function_user: CreateUserData, courses_api: CoursesApi, function_file: CreateFileData
    ):
        request = CreateCourseRequestSchema(preview_file_id=function_file.id, created_by_user_id=function_user.id)
        response = courses_api.client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetCourseResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.create_course_response(request, response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
        courses_api.assertions.course_found(course_id=response_data.course.id, client=courses_api.client)

    @allure.severity(Severity.BLOCKER)
    @allure.title(TITLE + TitleCheck.ONLY_REQUIRED_FIELDS)
    def test_create_course_with_only_required_fields(
        self, function_user: CreateUserData, courses_api: CoursesApi, function_file: CreateFileData
    ):
        request = CreateCourseRequestSchema(
            max_score=None,
            min_score=None,
            estimated_time=None,
            preview_file_id=function_file.id,
            created_by_user_id=function_user.id,
        )
        response = courses_api.client.create_course_api(request=request)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetCourseResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.create_course_response(request, response_data)
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
        courses_api.assertions.course_found(course_id=response_data.course.id, client=courses_api.client)
