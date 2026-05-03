import allure

from api_course.errors.schema.base import ValidationErrorSchema
from api_course.errors.schema.response import ValidationErrorResponseSchema
from testdata.fields.alias import FieldsAlias
from testdata.allure.text import TitleAction, TitleError
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("VALIDATION_ERRORS_ASSERTIONS")


class ValidationErrorsAssertions(Assertions):
    """
    Класс для работы с проверками ошибок валидации.
    """

    @allure.step(TitleAction.CHECK + TitleError.A_VALIDATION_ERROR)
    def error(self, actual: ValidationErrorSchema, expected: ValidationErrorSchema):
        """
        Проверяет, что объект ошибки валидации соответствует ожидаемому значению.

        :param actual: Фактическая ошибка.
        :param expected: Ожидаемая ошибка.
        :raises AssertionError: Если значения полей не совпадают.
        """
        logger.info(TitleAction.CHECK + TitleError.A_VALIDATION_ERROR)

        self.equal(actual=actual.type, expected=expected.type, name=FieldsAlias.TYPE)
        self.equal(actual=actual.input, expected=expected.input, name=FieldsAlias.INPUT)
        self.equal(actual=actual.context, expected=expected.context, name=FieldsAlias.CONTEXT)
        self.equal(actual=actual.message, expected=expected.message, name=FieldsAlias.MESSAGE)
        self.equal(actual=actual.location, expected=expected.location, name=FieldsAlias.LOCATION)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.VALIDATION_ERROR)
    def error_response(self, actual: ValidationErrorResponseSchema, expected: ValidationErrorResponseSchema):
        """
        Проверяет, что объект ответа API с ошибками валидации соответствует ожидаемому значению.

        :param actual: Фактический ответ API.
        :param expected: Ожидаемый ответ API.
        :raises AssertionError: Если значения полей не совпадают.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.VALIDATION_ERROR)

        self.length(actual=actual.details, expected=expected.details, name=FieldsAlias.DETAILS)
        for index, detail in enumerate(expected.details):
            self.error(actual=actual.details[index], expected=detail)
