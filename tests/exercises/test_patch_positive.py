from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.exercises.api import CreateExerciseData, ExercisesApi
from api_course.exercises.schema.request import UpdateExerciseRequestSchema
from api_course.exercises.schema.response import GetExerciseResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity

TITLE = TitleAction.UPDATING + TitleEntity.A_EXERCISE + TitleCheck.WITH_CORRECT_DATA


@pytest.mark.patch
@pytest.mark.exercises
@pytest.mark.regression
@allure.epic(AllureEpic.EXERCISES)
@allure.parent_suite(AllureEpic.EXERCISES)
@allure.feature(HttpMethod.PATCH)
@allure.suite(HttpMethod.PATCH)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestExercisesPatchPositive:
    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleCheck.ALL_FIELDS)
    def test_update_exercise_with_all_fields(self, exercises_api: ExercisesApi, function_exercise: CreateExerciseData):
        request = UpdateExerciseRequestSchema()
        response = exercises_api.client.update_exercise_api(exercise_id=function_exercise.id, request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetExerciseResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.update_exercise_response(request, response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleCheck.OPTIONAL_FIELDS)
    @pytest.mark.parametrize(
        "optional_field", ["title", "max_score", "min_score", "order_index", "description", "estimated_time"]
    )
    def test_update_exercise_with_optional_fields(
        self, optional_field: str, exercises_api: ExercisesApi, function_exercise: CreateExerciseData
    ):
        request_dict = {
            "title": None,
            "max_score": None,
            "min_score": None,
            "order_index": None,
            "description": None,
            "estimated_time": None,
        }
        request_dict.pop(optional_field)
        request = UpdateExerciseRequestSchema(**request_dict)
        response = exercises_api.client.update_exercise_api(exercise_id=function_exercise.id, request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetExerciseResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.update_exercise_response(request, response_data, function_exercise.response)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
