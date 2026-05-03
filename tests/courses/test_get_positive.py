from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi, CreateCourseData
from api_course.courses.schema.request import GetCoursesQuerySchema
from api_course.courses.schema.response import GetCourseResponseSchema, GetCoursesResponseSchema
from api_course.users.api import CreateUserData
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.get
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.GET)
@allure.suite(HttpMethod.GET)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestCoursesGetPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.GETTING + TitleEntity.A_COURSE + TitleCheck.WITH_CORRECT_DATA)
    def test_get_course_with_correct_data(self, courses_api: CoursesApi, function_course: CreateCourseData):
        response = courses_api.client.get_course_api(course_id=function_course.id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetCourseResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.get_course_response(
            get_course_response=response_data, create_course_response=function_course.response
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.GETTING + TitleEntity.A_COURSES + TitleCheck.WITH_CORRECT_DATA)
    def test_get_courses(
        self,
        courses_api: CoursesApi,
        function_user: CreateUserData,
        function_list_courses: list[GetCourseResponseSchema],
    ):
        query = GetCoursesQuerySchema(user_id=function_user.id)
        response = courses_api.client.get_courses_api(query=query)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetCoursesResponseSchema.model_validate_json(json_data=response.text)
        courses_api.assertions.get_courses_response(
            get_courses_response=response_data, create_course_responses=function_list_courses
        )
        courses_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
