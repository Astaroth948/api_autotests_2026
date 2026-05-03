from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.exercises.api import CreateExerciseData, ExercisesApi
from api_course.exercises.client import ExercisesClient
from testdata.fields.alias import FieldsAlias
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.DELETING + TitleEntity.A_EXERCISE + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.delete
@pytest.mark.exercises
@pytest.mark.regression
@allure.epic(AllureEpic.EXERCISES)
@allure.parent_suite(AllureEpic.EXERCISES)
@allure.feature(HttpMethod.DELETE)
@allure.suite(HttpMethod.DELETE)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestExercisesDeleteNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + FieldsAlias.EXERCISE_ID_PATH)
    def test_delete_exercise_with_empty_exercise_id(self, exercises_api: ExercisesApi):
        exercise_id = ''
        response = exercises_api.client.delete_exercise_api(exercise_id=exercise_id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + FieldsAlias.EXERCISE_ID_PATH)
    def test_delete_exercise_with_incorrect_exercise_id(self, exercises_api: ExercisesApi):
        exercise_id = 'incorrect-exercise-id'
        response = exercises_api.client.delete_exercise_api(exercise_id=exercise_id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.EXERCISE_ID_PATH, input_value=exercise_id, actual=response_data
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_delete_exercise_unauthorized_user(
        self,
        unauthorized_exercises_client: ExercisesClient,
        function_exercise: CreateExerciseData,
        exercises_api: ExercisesApi,
    ):
        response = unauthorized_exercises_client.delete_exercise_api(exercise_id=function_exercise.id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.errors.not_authenticated_response(actual=response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @pytest.mark.skip(reason="Тест возвращает HTTP статус 200, ожидается 404")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + FieldsAlias.EXERCISE_ID_PATH + TitleAction.DEMO)
    def test_delete_exercise_with_nonexistent_exercise_id(self, exercises_api: ExercisesApi):
        exercise_id = fake.uuid4()
        response = exercises_api.client.delete_exercise_api(exercise_id=exercise_id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
