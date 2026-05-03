from http import HTTPStatus

import allure

from api_course.courses.client import CoursesClient
from api_course.courses.schema.base import CourseSchema
from api_course.courses.schema.request import CreateCourseRequestSchema, UpdateCourseRequestSchema
from api_course.courses.schema.response import GetCourseResponseSchema, GetCoursesResponseSchema
from api_course.errors.assertions import ErrorsAssertions
from api_course.errors.schema.response import InternalErrorResponseSchema
from api_course.errors.string import StringErrorsAssertions
from api_course.errors.uuid import UuidErrorsAssertions
from api_course.files.assertions import FilesAssertions
from api_course.users.assertions import UsersAssertions
from testdata.errors.internal import NotFoundErrors
from testdata.fields.alias import FieldsAlias
from testdata.allure.text import TitleAction, TitleCheck, TitleEntity
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("COURSES_ASSERTIONS")


class CoursesAssertions(Assertions):
    """
    Класс для проверок ошибок курсов.
    """

    def __init__(self):
        super().__init__()
        self.errors = ErrorsAssertions()
        self.files = FilesAssertions()
        self.string = StringErrorsAssertions()
        self.uuid = UuidErrorsAssertions()
        self.users = UsersAssertions()

    @allure.step(TitleAction.CHECK + TitleEntity.COURSE)
    def course(self, actual: CourseSchema, expected: CourseSchema):
        """
        Проверяет, что фактические данные курса соответствуют ожидаемым.

        :param actual: Фактические данные курса.
        :param expected: Ожидаемые данные курса.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK + TitleEntity.COURSE)

        self.equal(actual=actual.id, expected=expected.id, name=FieldsAlias.ID)
        self.equal(actual=actual.title, expected=expected.title, name=FieldsAlias.TITLE)
        self.equal(actual=actual.max_score, expected=expected.max_score, name=FieldsAlias.MAX_SCORE)
        self.equal(actual=actual.min_score, expected=expected.min_score, name=FieldsAlias.MIN_SCORE)
        self.equal(actual=actual.description, expected=expected.description, name=FieldsAlias.DESCRIPTION)
        self.equal(actual=actual.estimated_time, expected=expected.estimated_time, name=FieldsAlias.ESTIMATED_TIME)
        self.files.file(actual=actual.preview_file, expected=expected.preview_file)
        self.users.user(actual=actual.created_by_user, expected=expected.created_by_user)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_COURSE)
    def get_course_response(
        self, get_course_response: GetCourseResponseSchema, create_course_response: GetCourseResponseSchema
    ):
        """
        Проверяет, что ответ на получение курса соответствует ответу на его создание.

        :param get_course_response: Ответ API при запросе данных курса.
        :param create_course_response: Ответ API при создании курса.
        :raises AssertionError: Если данные курса не совпадают.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_COURSE)

        self.course(actual=get_course_response.course, expected=create_course_response.course)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_COURSES)
    def get_courses_response(
        self, get_courses_response: GetCoursesResponseSchema, create_course_responses: list[GetCourseResponseSchema]
    ):
        """
        Проверяет, что ответ на получение списка курсов соответствует ответам на их создание.

        :param get_courses_response: Ответ API при запросе списка курсов.
        :param create_course_responses: Список API ответов на создание курсов.
        :raises AssertionError: Если данные курсов не совпадают.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_COURSES)

        self.length(actual=get_courses_response.courses, expected=create_course_responses, name=FieldsAlias.COURSES)
        for index, create_course_response in enumerate(create_course_responses):
            self.course(actual=get_courses_response.courses[index], expected=create_course_response.course)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_COURSE)
    def create_course_response(self, request: CreateCourseRequestSchema, response: GetCourseResponseSchema):
        """
        Проверяет, что ответ на создание курса соответствует запросу.

        :param request: Исходный запрос на создание курса.
        :param response: Ответ API с данными созданного курса.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_COURSE)

        self.is_true(actual=response.course.id, name=FieldsAlias.ID)
        self.equal(actual=response.course.title, expected=request.title, name=FieldsAlias.TITLE)
        self.equal(actual=response.course.max_score, expected=request.max_score, name=FieldsAlias.MAX_SCORE)
        self.equal(actual=response.course.min_score, expected=request.min_score, name=FieldsAlias.MIN_SCORE)
        self.equal(actual=response.course.description, expected=request.description, name=FieldsAlias.DESCRIPTION)
        self.equal(
            actual=response.course.estimated_time, expected=request.estimated_time, name=FieldsAlias.ESTIMATED_TIME
        )
        self.equal(
            actual=response.course.preview_file.id, expected=request.preview_file_id, name=FieldsAlias.PREVIEW_FILE_ID
        )
        self.equal(
            actual=response.course.created_by_user.id,
            expected=request.created_by_user_id,
            name=FieldsAlias.CREATED_BY_USER_ID,
        )

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_COURSE)
    def update_course_response(
        self,
        request: UpdateCourseRequestSchema,
        response: GetCourseResponseSchema,
        create_course_response: GetCourseResponseSchema | None = None,
    ):
        """
        Проверяет, что ответ на обновление курса соответствует данным из запроса или ответа на его создание.

        :param request: Исходный запрос на обновление курса.
        :param response: Ответ API с обновленными данными курса.
        :param optional create_course_response: Исходный запрос на создание курса для проверки, что необновленные поля остались прежними.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_COURSE)

        if request.title is not None:
            expected_title = request.title
        else:
            expected_title = create_course_response.course.title
        self.equal(actual=response.course.title, expected=expected_title, name=FieldsAlias.TITLE)

        if request.max_score is not None:
            expected_max_score = request.max_score
        else:
            expected_max_score = create_course_response.course.max_score
        self.equal(actual=response.course.max_score, expected=expected_max_score, name=FieldsAlias.MAX_SCORE)

        if request.min_score is not None:
            expected_min_score = request.min_score
        else:
            expected_min_score = create_course_response.course.min_score
        self.equal(actual=response.course.min_score, expected=expected_min_score, name=FieldsAlias.MIN_SCORE)

        if request.description is not None:
            expected_description = request.description
        else:
            expected_description = create_course_response.course.description
        self.equal(actual=response.course.description, expected=expected_description, name=FieldsAlias.DESCRIPTION)

        if request.estimated_time is not None:
            expected_estimated_time = request.estimated_time
        else:
            expected_estimated_time = create_course_response.course.estimated_time
        self.equal(
            actual=response.course.estimated_time, expected=expected_estimated_time, name=FieldsAlias.ESTIMATED_TIME
        )

    @allure.step(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_COURSE)
    def course_found(self, course_id: str, client: CoursesClient):
        """
        Проверяет, что курс существует.

        :param course_id: Идентификатор курса.
        :param client: Объект клиента для поиска курса.
        :raises AssertionError: Если статус код запроса на получение курса не 200
        """
        logger.info(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_COURSE)

        response = client.get_course_api(course_id=course_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.OK)

    @allure.step(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_COURSE)
    def course_not_found(self, course_id: str, client: CoursesClient):
        """
        Проверяет, что курс не существует.

        :param course_id: Идентификатор курса.
        :param client: Объект клиента для поиска курса.
        :raises AssertionError: Если статус код запроса на получение курса не 404
        """
        logger.info(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_COURSE)

        response = client.get_course_api(course_id=course_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_COURSE)
    def course_not_found_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если курс не найден.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "Course not found"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_COURSE)

        expected = InternalErrorResponseSchema(details=NotFoundErrors.COURSE)
        self.errors.internal.error_response(actual=actual, expected=expected)
