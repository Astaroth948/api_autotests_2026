from http import HTTPStatus

import allure

from api_course.errors.assertions import ErrorsAssertions
from api_course.errors.email import EmailErrorsAssertions
from api_course.errors.schema.response import InternalErrorResponseSchema
from api_course.errors.string import StringErrorsAssertions
from api_course.errors.uuid import UuidErrorsAssertions
from api_course.users.private_client import PrivateUsersClient
from api_course.users.schema.base import UserSchema
from api_course.users.schema.request import CreateUserRequestSchema, UpdateUserRequestSchema
from api_course.users.schema.response import GetUserResponseSchema
from testdata.errors.internal import NotFoundErrors, UnauthorizedErrors
from testdata.fields.alias import FieldsAlias
from testdata.allure.text import TitleAction, TitleCheck, TitleEntity, TitleError
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("USERS_ASSERTIONS")


class UsersAssertions(Assertions):
    """
    Класс для проверок ошибок пользователей.
    """

    def __init__(self):
        super().__init__()
        self.errors = ErrorsAssertions()
        self.email = EmailErrorsAssertions()
        self.string = StringErrorsAssertions()
        self.uuid = UuidErrorsAssertions()

    @allure.step(TitleAction.CHECK + TitleEntity.A_USER)
    def user(self, actual: UserSchema, expected: UserSchema):
        """
        Проверяет, что фактические данные пользователя соответствуют ожидаемым.

        :param actual: Фактические данные пользователя.
        :param expected: Ожидаемые данные пользователя.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK + TitleEntity.A_USER)

        self.equal(actual=actual.id, expected=expected.id, name=FieldsAlias.ID)
        self.equal(actual=actual.email, expected=expected.email, name=FieldsAlias.EMAIL)
        self.equal(actual=actual.last_name, expected=expected.last_name, name=FieldsAlias.LAST_NAME)
        self.equal(actual=actual.first_name, expected=expected.first_name, name=FieldsAlias.FIRST_NAME)
        self.equal(actual=actual.middle_name, expected=expected.middle_name, name=FieldsAlias.MIDDLE_NAME)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_USER)
    def get_user_response(self, get_user_response: GetUserResponseSchema, create_user_response: GetUserResponseSchema):
        """
        Проверяет, что ответ на получение пользователя соответствует ответу на его создание.

        :param get_user_response: Ответ API при запросе данных пользователя.
        :param create_user_response: Ответ API при создании пользователя.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.GETTING + TitleEntity.A_USER)

        self.user(actual=get_user_response.user, expected=create_user_response.user)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_USER)
    def create_user_response(self, request: CreateUserRequestSchema, response: GetUserResponseSchema):
        """
        Проверяет, что ответ на создание пользователя соответствует запросу.

        :param request: Исходный запрос на создание пользователя.
        :param response: Ответ API с данными созданного пользователя.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.CREATING + TitleEntity.A_USER)

        self.equal(actual=response.user.email, expected=request.email, name=FieldsAlias.EMAIL)
        self.equal(actual=response.user.last_name, expected=request.last_name, name=FieldsAlias.LAST_NAME)
        self.equal(actual=response.user.first_name, expected=request.first_name, name=FieldsAlias.FIRST_NAME)
        self.equal(actual=response.user.middle_name, expected=request.middle_name, name=FieldsAlias.MIDDLE_NAME)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_USER)
    def update_user_response(
        self,
        request: UpdateUserRequestSchema,
        response: GetUserResponseSchema,
        create_user_response: GetUserResponseSchema | None = None,
    ):
        """
        Проверяет, что ответ на обновление пользователя соответствует данным из запроса или ответа на его создание.

        :param request: Исходный запрос на обновление пользователя.
        :param response: Ответ API с обновленными данными пользователя.
        :param optional create_user_response: Исходный запрос на создание пользователя для проверки, что необновленные поля остались прежними.
        :raises AssertionError: Если хотя бы одно поле не совпадает.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_USER)

        if request.email is not None:
            expected_email = request.email
        else:
            expected_email = create_user_response.user.email
        self.equal(actual=response.user.email, expected=expected_email, name=FieldsAlias.EMAIL)

        if request.last_name is not None:
            expected_last_name = request.last_name
        else:
            expected_last_name = create_user_response.user.last_name
        self.equal(actual=response.user.last_name, expected=expected_last_name, name=FieldsAlias.LAST_NAME)

        if request.first_name is not None:
            expected_first_name = request.first_name
        else:
            expected_first_name = create_user_response.user.first_name
        self.equal(actual=response.user.first_name, expected=expected_first_name, name=FieldsAlias.FIRST_NAME)

        if request.middle_name is not None:
            expected_middle_name = request.middle_name
        else:
            expected_middle_name = create_user_response.user.middle_name
        self.equal(actual=response.user.middle_name, expected=expected_middle_name, name=FieldsAlias.MIDDLE_NAME)

    @allure.step(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_USER)
    def user_found(self, user_id: str, client: PrivateUsersClient):
        """
        Проверяет, что пользователь существует.

        :param user_id: Идентификатор пользователя.
        :param client: Объект клиента для поиска пользователя.
        :raises AssertionError: Если статус код запроса на получение пользователя не 200
        """
        logger.info(TitleAction.CHECK + TitleCheck.PRESENCE + TitleEntity.A_USER)

        response = client.get_user_api(user_id=user_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.OK)

    @allure.step(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_USER)
    def user_not_found(self, user_id: str, client: PrivateUsersClient):
        """
        Проверяет, что пользователь не существует.

        :param user_id: Идентификатор пользователя.
        :param client: Объект клиента для поиска пользователя.
        :raises AssertionError: Если статус код запроса на получение пользователя не 404
        """
        logger.info(TitleAction.CHECK + TitleCheck.ABSENCE + TitleEntity.A_USER)

        response = client.get_user_api(user_id=user_id)
        self.status_code(actual=response.status_code, expected=HTTPStatus.NOT_FOUND)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_USER)
    def user_not_found_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если пользователь не найден.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "User not found"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleCheck.ABSENCE + TitleEntity.A_USER)

        expected = InternalErrorResponseSchema(details=NotFoundErrors.USER)
        self.errors.internal.error_response(actual=actual, expected=expected)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_AUTHENTICATION_TOKEN)
    def invalid_authentication_token_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если был отправлен некорректный токен авторизации.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "Invalid or expired token"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_AUTHENTICATION_TOKEN)

        expected = InternalErrorResponseSchema(details=UnauthorizedErrors.AUTHENTICATION_TOKEN)
        self.errors.internal.error_response(actual=actual, expected=expected)
