from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CreateCourseData
from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.exercises.api import CreateExerciseData, ExercisesApi
from api_course.exercises.client import ExercisesClient
from api_course.exercises.schema.request import GetExercisesQuerySchema
from testdata.errors.validation_data import ValidationErrorLocationType
from testdata.fields.alias import FieldsAlias
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE_EXERCISE = TitleAction.GETTING + TitleEntity.A_EXERCISE + TitleCheck.WITH_INCORRECT_DATA
TITLE_EXERCISES = TitleAction.GETTING + TitleEntity.A_EXERCISES + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.get
@pytest.mark.exercises
@pytest.mark.regression
@allure.epic(AllureEpic.EXERCISES)
@allure.parent_suite(AllureEpic.EXERCISES)
@allure.feature(HttpMethod.GET)
@allure.suite(HttpMethod.GET)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestExercisesGetNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_EXERCISE + TitleError.EMPTY_VALUE + FieldsAlias.EXERCISE_ID_PATH)
    def test_get_exercise_with_empty_exercise_id(self, exercises_api: ExercisesApi):
        exercise_id = ''
        response = exercises_api.client.get_exercise_api(exercise_id=exercise_id)

        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.TEMPORARY_REDIRECT)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_EXERCISE + TitleError.INCORRECT_VALUE + FieldsAlias.EXERCISE_ID_PATH)
    def test_get_exercise_with_incorrect_exercise_id(self, exercises_api: ExercisesApi):
        exercise_id = 'incorrect-exercise-id'
        response = exercises_api.client.get_exercise_api(exercise_id=exercise_id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.EXERCISE_ID_PATH, input_value=exercise_id, actual=response_data
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_EXERCISE + TitleError.NONEXISTENT_VALUE + FieldsAlias.EXERCISE_ID_PATH)
    def test_get_exercise_with_nonexistent_exercise_id(self, exercises_api: ExercisesApi):
        exercise_id = fake.uuid4()
        response = exercises_api.client.get_exercise_api(exercise_id=exercise_id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.exercise_not_found_response(actual=response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE_EXERCISE + TitleError.UNAUTHORIZED_USER)
    def test_get_exercise_unauthorized_user(
        self,
        unauthorized_exercises_client: ExercisesClient,
        function_exercise: CreateExerciseData,
        exercises_api: ExercisesApi,
    ):
        response = unauthorized_exercises_client.get_exercise_api(exercise_id=function_exercise.id)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.errors.not_authenticated_response(actual=response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_EXERCISES + TitleError.EMPTY_VALUE + FieldsAlias.COURSE_ID)
    def test_get_exercises_with_empty_course_id(self, exercises_api: ExercisesApi):
        course_id = ''
        query = GetExercisesQuerySchema(course_id=course_id)
        response = exercises_api.client.get_exercises_api(query=query)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.uuid.with_incorrect_length_uuid_response(
            input_field=FieldsAlias.COURSE_ID,
            input_value=course_id,
            actual=response_data,
            location_type=ValidationErrorLocationType.QUERY,
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_EXERCISES + TitleError.INCORRECT_VALUE + FieldsAlias.COURSE_ID)
    def test_get_exercises_with_incorrect_course_id(self, exercises_api: ExercisesApi):
        course_id = 'incorrect-exercise-id'
        query = GetExercisesQuerySchema(course_id=course_id)
        response = exercises_api.client.get_exercises_api(query=query)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=FieldsAlias.COURSE_ID,
            input_value=course_id,
            actual=response_data,
            location_type=ValidationErrorLocationType.QUERY,
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE_EXERCISES + TitleError.UNAUTHORIZED_USER)
    def test_get_exercises_unauthorized_user(
        self,
        unauthorized_exercises_client: ExercisesClient,
        function_course: CreateCourseData,
        exercises_api: ExercisesApi,
    ):
        query = GetExercisesQuerySchema(course_id=function_course.id)
        response = unauthorized_exercises_client.get_exercises_api(query=query)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.errors.not_authenticated_response(actual=response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.issue(url="https://example.jira/API-113", name="API-113")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE_EXERCISES + TitleError.NONEXISTENT_VALUE + FieldsAlias.COURSE_ID + TitleAction.DEMO)
    def test_get_exercises_with_nonexistent_course_id(self, exercises_api: ExercisesApi):
        course_id = fake.uuid4()
        query = GetExercisesQuerySchema(course_id=course_id)
        response = exercises_api.client.get_exercises_api(query=query)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
