from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CreateCourseData
from api_course.exercises.api import ExercisesApi
from api_course.exercises.schema.request import CreateExerciseRequestSchema
from api_course.exercises.schema.response import GetExerciseResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity

TITLE = TitleAction.CREATING + TitleEntity.A_EXERCISE + TitleCheck.WITH_CORRECT_DATA


@pytest.mark.post
@pytest.mark.exercises
@pytest.mark.regression
@allure.epic(AllureEpic.EXERCISES)
@allure.parent_suite(AllureEpic.EXERCISES)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestExercisesPostPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TITLE + TitleCheck.ALL_FIELDS)
    def test_create_exercise_with_all_fields(self, function_course: CreateCourseData, exercises_api: ExercisesApi):
        request = CreateExerciseRequestSchema(course_id=function_course.id)
        response = exercises_api.client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetExerciseResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.create_exercise_response(request, response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
        exercises_api.assertions.exercise_found(exercise_id=response_data.exercise.id, client=exercises_api.client)

    @allure.severity(Severity.BLOCKER)
    @allure.title(TITLE + TitleCheck.ONLY_REQUIRED_FIELDS)
    def test_create_exercise_with_only_required_fields(
        self, function_course: CreateCourseData, exercises_api: ExercisesApi
    ):
        request = CreateExerciseRequestSchema(order_index=None, course_id=function_course.id)
        response = exercises_api.client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetExerciseResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.create_exercise_response(request, response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
        exercises_api.assertions.exercise_found(exercise_id=response_data.exercise.id, client=exercises_api.client)
