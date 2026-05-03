import allure
from pydantic import EmailStr

from api_course.errors.internal import InternalErrorsAssertions
from api_course.errors.schema.response import InternalErrorResponseSchema
from testdata.errors.internal import ForbiddenErrors, UnauthorizedErrors
from testdata.allure.text import CheckEmail, TitleAction, TitleError
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("ERRORS_ASSERTIONS")


class ErrorsAssertions(Assertions):
    """
    Класс для проверок ошибок.
    """

    def __init__(self):
        super().__init__()
        self.internal = InternalErrorsAssertions()

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.UNAUTHORIZED_USER)
    def not_authenticated_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если действие, требующее авторизации,
        совершается неавторизованным пользователем.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "Not authenticated"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.UNAUTHORIZED_USER)

        expected = InternalErrorResponseSchema(details=UnauthorizedErrors.NOT_AUTHENTICATED)
        self.internal.error_response(actual=actual, expected=expected)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.ALREADY_EXISTS)
    def email_already_exists_response(self, actual: InternalErrorResponseSchema, email: EmailStr):
        """
        Проверяет ответ с ошибкой, если email уже существует.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "User with email {email} already exists"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.ALREADY_EXISTS)

        expected = InternalErrorResponseSchema(details=ForbiddenErrors.EMAIL_ALREADY_EXISTS.format(email=email))
        self.internal.error_response(actual=actual, expected=expected)
