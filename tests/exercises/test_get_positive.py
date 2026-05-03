from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CreateCourseData
from api_course.exercises.api import CreateExerciseData, ExercisesApi
from api_course.exercises.schema.request import GetExercisesQuerySchema
from api_course.exercises.schema.response import GetExerciseResponseSchema, GetExercisesResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.get
@pytest.mark.exercises
@pytest.mark.regression
@allure.epic(AllureEpic.EXERCISES)
@allure.parent_suite(AllureEpic.EXERCISES)
@allure.feature(HttpMethod.GET)
@allure.suite(HttpMethod.GET)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestExercisesGetPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.GETTING + TitleEntity.A_EXERCISE + TitleCheck.WITH_CORRECT_DATA)
    def test_get_exercise_with_correct_data(self, exercises_api: ExercisesApi, function_exercise: CreateExerciseData):
        response = exercises_api.client.get_exercise_api(exercise_id=function_exercise.id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetExerciseResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.get_exercise_response(
            get_exercise_response=response_data, create_exercise_response=function_exercise.response
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.GETTING + TitleEntity.A_EXERCISES + TitleCheck.WITH_CORRECT_DATA)
    def test_get_exercises_with_correct_data(
        self,
        exercises_api: ExercisesApi,
        function_course: CreateCourseData,
        function_list_exercises: list[GetExerciseResponseSchema],
    ):
        query = GetExercisesQuerySchema(course_id=function_course.id)
        response = exercises_api.client.get_exercises_api(query=query)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetExercisesResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.get_exercises_response(
            get_exercises_response=response_data, create_exercise_responses=function_list_exercises
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
