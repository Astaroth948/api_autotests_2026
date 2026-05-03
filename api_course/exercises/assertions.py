from http import HTTPStatus

import allure

from api_course.errors.assertions import ErrorsAssertions
from api_course.errors.schema.response import InternalErrorResponseSchema
from api_course.errors.string import StringErrorsAssertions
from api_course.errors.uuid import UuidErrorsAssertions
from api_course.exercises.client import ExercisesClient
from api_course.exercises.schema.base import ExerciseSchema
from api_course.exercises.schema.request import CreateExerciseRequestSchema, UpdateExerciseRequestSchema
from api_course.exercises.schema.response import GetExerciseResponseSchema, GetExercisesResponseSchema
from testdata.errors.internal import NotFoundErrors
from testdata.fields.alias import FieldsAlias
from testdata.allure.text import TitleAction, TitleCheck, TitleEntity
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("EXERCISES_ASSERTIONS")


class ExercisesAssertions(Assertions):
    """
    Класс для проверок ошибок заданий.
    """

    def __init__(self):
        super().__init__()
        self.errors = ErrorsAssertions()
        self.string = StringErrorsAssertions()
        self.uuid = UuidErrorsAssertions()

    @allure.step(TitleAction.CHECK + TitleEntity.EXERCISE)
    def exercise(self, actual: ExerciseSchema, expected: ExerciseSchema):
        """
        Проверяет, что фактические данные задания соответствуют ожидаемым.

        :param actual: Фактические данные задания.
        :param expected: Ожидаемые данные задания.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK + TitleEntity.EXERCISE)

        self.equal(actual=actual.id, expected=expected.id, name=FieldsAlias.ID)
        self.equal(actual=actual.title, expected=expected.title, name=FieldsAlias.TITLE)
        self.equal(actual=actual.course_id, expected=expected.course_id, name=FieldsAlias.COURSE_ID)
        self.equal(actual=actual.max_score, expected=expected.max_score, name=FieldsAlias.MAX_SCORE)
        self.equal(actual=actual.min_score, expected=expected.min_score, name=FieldsAlias.MIN_SCORE)
        self.equal(actual=actual.order_index, expected=expected.order_index, name=FieldsAlias.ORDER_INDEX)
        self.equal(actual=actual.description, expected=expected.description, name=FieldsAlias.DESCRIPTION)
        self.equal(actual=actual.estimated_time, expected=expected.estimated_time, name=FieldsAlias.ESTIMATED_TIME)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_EXERCISE)
    def get_exercise_response(
        self, get_exercise_response: GetExerciseResponseSchema, create_exercise_response: GetExerciseResponseSchema
    ):
        """
        Проверяет, что ответ на получение задания соответствует ответу на его создание.

        :param get_exercise_response: Ответ API при запросе данных задания.
        :param create_exercise_response: Ответ API при создании задания.
        :raises AssertionError: Если данные задания не совпадают.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_EXERCISE)

        self.exercise(actual=get_exercise_response.exercise, expected=create_exercise_response.exercise)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_EXERCISES)
    def get_exercises_response(
        self,
        get_exercises_response: GetExercisesResponseSchema,
        create_exercise_responses: list[GetExerciseResponseSchema],
    ):
        """
        Проверяет, что ответ на получение списка заданий соответствует ответам на их создание.

        :param get_exercises_response: Ответ API при запросе списка заданий.
        :param create_exercise_responses: Список API ответов на создание заданий.
        :raises AssertionError: Если данные заданий не совпадают.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_EXERCISES)

        self.length(
            actual=get_exercises_response.exercises, expected=create_exercise_responses, name=FieldsAlias.EXERCISES
        )
        for index, create_exercise_response in enumerate(create_exercise_responses):
            self.exercise(actual=get_exercises_response.exercises[index], expected=create_exercise_response.exercise)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_EXERCISE)
    def create_exercise_response(self, request: CreateExerciseRequestSchema, response: GetExerciseResponseSchema):
        """
        Проверяет, что ответ на создание задания соответствует запросу.

        :param request: Исходный запрос на создание задания.
        :param response: Ответ API с данными созданного задания.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        DEFAULT_ORDER_INDEX = 0
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_EXERCISE)

        self.is_true(actual=response.exercise.id, name=FieldsAlias.ID)
        self.equal(actual=response.exercise.title, expected=request.title, name=FieldsAlias.TITLE)
        self.equal(actual=response.exercise.course_id, expected=request.course_id, name=FieldsAlias.COURSE_ID)
        self.equal(actual=response.exercise.max_score, expected=request.max_score, name=FieldsAlias.MAX_SCORE)
        self.equal(actual=response.exercise.min_score, expected=request.min_score, name=FieldsAlias.MIN_SCORE)

        if request.order_index is not None:
            expected_order_index = request.order_index
        else:
            expected_order_index = DEFAULT_ORDER_INDEX
        self.equal(actual=response.exercise.order_index, expected=expected_order_index, name=FieldsAlias.ORDER_INDEX)

        self.equal(actual=response.exercise.description, expected=request.description, name=FieldsAlias.DESCRIPTION)
        self.equal(
            actual=response.exercise.estimated_time, expected=request.estimated_time, name=FieldsAlias.ESTIMATED_TIME
        )

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_EXERCISE)
    def update_exercise_response(
        self,
        request: UpdateExerciseRequestSchema,
        response: GetExerciseResponseSchema,
        create_exercise_response: GetExerciseResponseSchema | None = None,
    ):
        """
        Проверяет, что ответ на обновление задания соответствует данным из запроса или ответа на его создание.

        :param request: Исходный запрос на обновление задания.
        :param response: Ответ API с обновленными данными задания.
        :param optional create_exercise_response: Исходный запрос на создание задания для проверки, что необновленные поля остались прежними.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_EXERCISE)

        if request.title is not None:
            expected_title = request.title
        else:
            expected_title = create_exercise_response.exercise.title
        self.equal(actual=response.exercise.title, expected=expected_title, name=FieldsAlias.TITLE)

        if request.max_score is not None:
            expected_max_score = request.max_score
        else:
            expected_max_score = create_exercise_response.exercise.max_score
        self.equal(actual=response.exercise.max_score, expected=expected_max_score, name=FieldsAlias.MAX_SCORE)

        if request.min_score is not None:
            expected_min_score = request.min_score
        else:
            expected_min_score = create_exercise_response.exercise.min_score
        self.equal(actual=response.exercise.min_score, expected=expected_min_score, name=FieldsAlias.MIN_SCORE)

        if request.order_index is not None:
            expected_order_index = request.order_index
        else:
            expected_order_index = create_exercise_response.exercise.order_index
        self.equal(actual=response.exercise.order_index, expected=expected_order_index, name=FieldsAlias.ORDER_INDEX)

        if request.description is not None:
            expected_description = request.description
        else:
            expected_description = create_exercise_response.exercise.description
        self.equal(actual=response.exercise.description, expected=expected_description, name=FieldsAlias.DESCRIPTION)

        if request.estimated_time is not None:
            expected_estimated_time = request.estimated_time
        else:
            expected_estimated_time = create_exercise_response.exercise.estimated_time
        self.equal(
            actual=response.exercise.estimated_time, expected=expected_estimated_time, name=FieldsAlias.ESTIMATED_TIME
        )

    @allure.step(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_EXERCISE)
    def exercise_found(self, exercise_id: str, client: ExercisesClient):
        """
        Проверяет, что задание существует.

        :param exercise_id: Идентификатор задания.
        :param client: Объект клиента для поиска задания.
        :raises AssertionError: Если статус код запроса на получение задания не 200
        """
        logger.info(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_EXERCISE)

        response = client.get_exercise_api(exercise_id=exercise_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.OK)

    @allure.step(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_EXERCISE)
    def exercise_not_found(self, exercise_id: str, client: ExercisesClient):
        """
        Проверяет, что задание не существует.

        :param exercise_id: Идентификатор задания.
        :param client: Объект клиента для поиска задания.
        :raises AssertionError: Если статус код запроса на получение задания не 404
        """
        logger.info(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_EXERCISE)

        response = client.get_exercise_api(exercise_id=exercise_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_EXERCISE)
    def exercise_not_found_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если задание не найдено.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "Exercise not found"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_EXERCISE)

        expected = InternalErrorResponseSchema(details=NotFoundErrors.EXERCISE)
        self.errors.internal.error_response(actual=actual, expected=expected)
