import allure
from aenum import IntEnum

from api_course.errors.schema.response import ValidationErrorResponseSchema
from api_course.errors.validation import ValidationErrorsAssertions
from testdata.errors.validation import ValidationErrors
from testdata.allure.text import TitleAction, TitleError
from tools.logger import get_logger

logger = get_logger("STR_ERRORS_ASSERTIONS")


class StringErrorsAssertions(ValidationErrorsAssertions):
    """
    Класс для работы с проверками ошибок валидации строк.
    """

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.TOO_SHORT_VALUE + "{input_field}")
    def field_with_too_short_value_response(
        self, input_field: str, input_value: str, actual: ValidationErrorResponseSchema, min_length: int | IntEnum = 1
    ):
        """
        Проверяет ответ с ошибкой валидации, если у строки слишком короткое значение

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param min_length: Минимальная длина строки.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.TOO_SHORT_VALUE + f"{input_field}")

        expected = ValidationErrorResponseSchema(
            details=[
                ValidationErrors.get_string_too_short_error(
                    input_field=input_field, input_value=input_value, min_length=int(min_length)
                )
            ]
        )
        self.error_response(actual=actual, expected=expected)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.TOO_LONG_VALUE + "{input_field}")
    def field_with_too_long_value_response(
        self, input_field: str, input_value: str, actual: ValidationErrorResponseSchema, max_length: int | IntEnum
    ):
        """
        Проверяет ответ с ошибкой валидации, если у строки слишком длинное значение

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param max_length: Максимальная длина строки.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.TOO_LONG_VALUE + f"{input_field}")

        expected = ValidationErrorResponseSchema(
            details=[
                ValidationErrors.get_string_too_long_error(
                    input_field=input_field, input_value=input_value, max_length=int(max_length)
                )
            ]
        )
        self.error_response(actual=actual, expected=expected)
