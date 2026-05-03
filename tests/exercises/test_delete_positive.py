from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.exercises.api import CreateExerciseData, ExercisesApi
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity


@pytest.mark.delete
@pytest.mark.exercises
@pytest.mark.regression
@allure.epic(AllureEpic.EXERCISES)
@allure.parent_suite(AllureEpic.EXERCISES)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestExercisesDeletePositive:
    @allure.severity(Severity.CRITICAL)
    @allure.title(TitleAction.DELETING + TitleEntity.A_EXERCISE + TitleCheck.WITH_CORRECT_DATA)
    def test_delete_exercise_with_correct_data(
        self, exercises_api: ExercisesApi, function_exercise: CreateExerciseData
    ):
        response = exercises_api.client.delete_exercise_api(exercise_id=function_exercise.id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)
        exercises_api.assertions.exercise_not_found(exercise_id=function_exercise.id, client=exercises_api.client)
