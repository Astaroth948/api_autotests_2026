import allure

from api_course.errors.schema.response import InternalErrorResponseSchema
from testdata.fields.alias import FieldsAlias
from testdata.allure.text import TitleAction, TitleError
from tools.assertions import Assertions
from tools.logger import get_logger

logger = get_logger("INTERNAL_ERRORS_ASSERTIONS")


class InternalErrorsAssertions(Assertions):
    """
    Класс для работы с проверками внутренних ошибок.
    """

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INTERNAL_ERROR)
    def error_response(self, actual: InternalErrorResponseSchema, expected: InternalErrorResponseSchema):
        """
        Проверяет ответ с внутренней ошибкой. Например, ошибка 404 (Entity not found).

        :param actual: Фактический ответ API.
        :param expected: Ожидаемый ответ API.
        :raises AssertionError: Если значения полей не совпадают.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INTERNAL_ERROR)

        self.equal(actual=actual.details, expected=expected.details, name=FieldsAlias.DETAILS)
