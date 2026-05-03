import allure

from api_course.authentication.schema.request import RefreshRequestSchema
from api_course.authentication.schema.response import LoginResponseSchema
from api_course.errors.assertions import ErrorsAssertions
from api_course.errors.email import EmailErrorsAssertions
from api_course.errors.schema.response import InternalErrorResponseSchema
from testdata.errors.internal import UnauthorizedErrors
from testdata.fields.alias import FieldsAlias
from testdata.allure.text import TitleAction, TitleEntity, TitleError
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("AUTHENTICATION_ASSERTIONS")


class AuthenticationAssertions(Assertions):
    """
    Класс для проверок ошибок аутентификации.
    """

    def __init__(self):
        super().__init__()
        self.errors = ErrorsAssertions()
        self.email = EmailErrorsAssertions()

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.AUTHORIZATION)
    def login_response(self, response: LoginResponseSchema):
        """
        Проверяет корректность ответа при успешной авторизации.

        :param response: Объект ответа при запросе на авторизацию.
        :raises AssertionError: Если какое-либо из условий не выполняется.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.AUTHORIZATION)

        self.equal(actual=response.token.token_type, expected="bearer", name=FieldsAlias.TOKEN_TYPE)
        self.is_true(actual=response.token.access_token, name=FieldsAlias.ACCESS_TOKEN)
        self.is_true(actual=response.token.refresh_token, name=FieldsAlias.REFRESH_TOKEN)

    @allure.step(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_AUTH_TOKEN)
    def refresh_token_response(
        self,
        refresh_token_response: LoginResponseSchema,
        login_response: LoginResponseSchema,
        refresh_token_request: RefreshRequestSchema,
    ):
        """
        Проверяет корректность ответа при обновлении токена авторизации.

        :param refresh_token_response: Объект ответа при запросе на обновление токена.
        :param login_response: Объект ответа при запросе на авторизацию.
        :param refresh_token_request: Объект запроса на обновление токена.
        :raises AssertionError: Если какое-либо из условий не выполняется.
        """
        logger.info(TitleAction.CHECK_CORRECT_RESPONSE + TitleAction.UPDATING + TitleEntity.A_AUTH_TOKEN)

        self.equal(actual=refresh_token_response.token.token_type, expected="bearer", name=FieldsAlias.TOKEN_TYPE)
        self.equal(
            actual=refresh_token_response.token.refresh_token,
            expected=refresh_token_request.refresh_token,
            name=FieldsAlias.REFRESH_TOKEN,
        )
        self.not_equal(
            actual=refresh_token_response.token.access_token,
            expected=login_response.token.access_token,
            name=FieldsAlias.ACCESS_TOKEN,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_REFRESH_TOKEN)
    def incorrect_refresh_token_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если был отправлен некорректный токен обновления.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "Invalid or expired refresh token"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_REFRESH_TOKEN)

        expected = InternalErrorResponseSchema(details=UnauthorizedErrors.REFRESH_TOKEN)
        self.errors.internal.error_response(actual=actual, expected=expected)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_CREDENTIALS)
    def incorrect_credentials_response(self, actual: InternalErrorResponseSchema):
        """
        Проверяет ответ с ошибкой, если были отправлены некорректные учетные данные.

        :param actual: Фактический ответ.
        :raises AssertionError: Если фактический ответ не соответствует ошибке "Invalid credentials"
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_CREDENTIALS)

        expected = InternalErrorResponseSchema(details=UnauthorizedErrors.CREDENTIALS)
        self.errors.internal.error_response(actual=actual, expected=expected)
