from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CoursesApi, CreateCourseData
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.delete
@pytest.mark.courses
@pytest.mark.regression
@allure.epic(AllureEpic.COURSES)
@allure.parent_suite(AllureEpic.COURSES)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestCoursesDeletePositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.DELETING + TitleEntity.A_COURSE + TitleCheck.WITH_CORRECT_DATA)
    def test_delete_course_with_correct_data(self, courses_api: CoursesApi, function_course: CreateCourseData):
        response = courses_api.client.delete_course_api(course_id=function_course.id)
        courses_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)
        courses_api.assertions.course_not_found(course_id=function_course.id, client=courses_api.client)
