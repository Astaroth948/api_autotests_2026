from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.courses.api import CreateCourseData
from api_course.errors.schema.response import InternalErrorResponseSchema, ValidationErrorResponseSchema
from api_course.exercises.api import ExercisesApi
from api_course.exercises.client import ExercisesClient
from api_course.exercises.schema.request import CreateExerciseRequestSchema, IncorrectCreateExerciseRequestSchema
from testdata.errors.validation_data import ValidationErrorLocationType
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity, TitleError
from tools.fakers import fake

TITLE = TitleAction.CREATING + TitleEntity.A_EXERCISE + TitleCheck.WITH_INCORRECT_DATA


@pytest.mark.post
@pytest.mark.exercises
@pytest.mark.regression
@allure.epic(AllureEpic.EXERCISES)
@allure.parent_suite(AllureEpic.EXERCISES)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.NEGATIVE)
@allure.sub_suite(AllureStory.NEGATIVE)
class TestExercisesPostNegative:
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_SHORT_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, min_length",
        [
            ("title", FieldsAlias.TITLE, FieldsLength.MIN_TITLE),
            ("description", FieldsAlias.DESCRIPTION, FieldsLength.MIN_DESCRIPTION),
            ("estimated_time", FieldsAlias.ESTIMATED_TIME, FieldsLength.MIN_ESTIMATED_TIME),
        ],
    )
    def test_create_exercise_with_too_short_fields(
        self, field: str, alias: str, min_length: int, exercises_api: ExercisesApi, function_course: CreateCourseData
    ):
        value = ""
        request = IncorrectCreateExerciseRequestSchema(**{field: value}, course_id=function_course.id)
        response = exercises_api.client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.string.field_with_too_short_value_response(
            input_field=alias, input_value=value, actual=response_data, min_length=min_length
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.TOO_LONG_VALUE + "{alias}")
    @pytest.mark.parametrize(
        "field, alias, max_length",
        [
            ("title", FieldsAlias.TITLE, FieldsLength.MAX_TITLE),
            ("estimated_time", FieldsAlias.ESTIMATED_TIME, FieldsLength.MAX_ESTIMATED_TIME),
        ],
    )
    def test_create_exercise_with_too_long_fields(
        self, field: str, alias: str, max_length: int, exercises_api: ExercisesApi, function_course: CreateCourseData
    ):
        value = "f" * (max_length + 1)
        request = IncorrectCreateExerciseRequestSchema(**{field: value}, course_id=function_course.id)
        response = exercises_api.client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.string.field_with_too_long_value_response(
            input_field=alias, input_value=value, actual=response_data, max_length=max_length
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.EMPTY_VALUE + "{alias}")
    @pytest.mark.parametrize("field, alias", [("course_id", FieldsAlias.COURSE_ID)])
    def test_create_exercise_with_empty_id(self, field: str, alias: str, exercises_api: ExercisesApi):
        value = ""
        request = IncorrectCreateExerciseRequestSchema(**{field: value})
        response = exercises_api.client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.uuid.with_incorrect_length_uuid_response(
            input_field=alias, input_value=value, actual=response_data, location_type=ValidationErrorLocationType.BODY
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.INCORRECT_VALUE + "{alias}")
    @pytest.mark.parametrize("field, alias", [("course_id", FieldsAlias.COURSE_ID)])
    def test_create_exercise_with_incorrect_id(self, field: str, alias: str, exercises_api: ExercisesApi):
        value = "incorrect-id"
        request = IncorrectCreateExerciseRequestSchema(**{field: value})
        response = exercises_api.client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNPROCESSABLE_ENTITY)

        response_data = ValidationErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.uuid.with_incorrect_uuid_response(
            input_field=alias, input_value=value, actual=response_data, location_type=ValidationErrorLocationType.BODY
        )
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @pytest.mark.xfail(reason="Тест возвращает HTTP статус 200, ожидается 404")
    @allure.severity(Severity.NORMAL)
    @allure.title(TITLE + TitleError.NONEXISTENT_VALUE + "{alias}" + TitleAction.DEMO)
    @pytest.mark.parametrize("field, alias", [("course_id", FieldsAlias.COURSE_ID)])
    def test_create_exercise_with_nonexistent_id(self, field: str, alias: str, exercises_api: ExercisesApi):
        value = fake.uuid4()
        request = IncorrectCreateExerciseRequestSchema(**{field: value})
        response = exercises_api.client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)

    @allure.severity(Severity.CRITICAL)
    @allure.title(TITLE + TitleError.UNAUTHORIZED_USER)
    def test_create_exercise_unauthorized_user(
        self,
        unauthorized_exercises_client: ExercisesClient,
        function_course: CreateCourseData,
        exercises_api: ExercisesApi,
    ):
        request = CreateExerciseRequestSchema(course_id=function_course.id)
        response = unauthorized_exercises_client.create_exercise_api(request=request)
        exercises_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.UNAUTHORIZED)

        response_data = InternalErrorResponseSchema.model_validate_json(json_data=response.text)
        exercises_api.assertions.errors.not_authenticated_response(actual=response_data)
        exercises_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
