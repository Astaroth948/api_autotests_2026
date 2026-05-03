import allure

from api_course.errors.schema.response import ValidationErrorResponseSchema
from api_course.errors.validation import ValidationErrorsAssertions
from testdata.errors.validation import ValidationErrors
from testdata.errors.validation_data import ValidationErrorLocationType, ValidationErrorReason
from testdata.allure.text import TitleAction, TitleError
from tools.logger import get_logger

logger = get_logger("UUID_ERRORS_ASSERTIONS")


class UuidErrorsAssertions(ValidationErrorsAssertions):
    """
    Класс для работы с проверками ошибок валидации UUID.
    """

    def assertion_incorrect_uuid_error_response(
        self,
        input_field: str,
        input_value: str,
        actual: ValidationErrorResponseSchema,
        reason: ValidationErrorReason,
        location_type: ValidationErrorLocationType,
    ):
        """
        Генерирует и проверяет ответ с ошибкой валидации UUID

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param reason: Текст ошибки валидации.
        :param location_type: Место, где была обнаружена ошибка валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """

        expected = ValidationErrorResponseSchema(
            details=[
                ValidationErrors.get_incorrect_uuid_error(
                    input_field=input_field, input_value=input_value, location_type=location_type, reason=reason
                )
            ]
        )
        self.error_response(actual=actual, expected=expected)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_VALUE + "{input_field}")
    def with_incorrect_uuid_response(
        self,
        input_field: str,
        input_value: str,
        actual: ValidationErrorResponseSchema,
        location_type: ValidationErrorLocationType = ValidationErrorLocationType.PATH,
    ):
        """
        Проверяет ответ с ошибкой валидации, если у UUID некорректное значение

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param location_type: Место, где была обнаружена ошибка валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_VALUE + f"{input_field}")

        self.assertion_incorrect_uuid_error_response(
            input_field=input_field,
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.INCORRECT_UUID,
            location_type=location_type,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_LENGTH + "{input_field}")
    def with_incorrect_length_uuid_response(
        self,
        input_field: str,
        input_value: str,
        actual: ValidationErrorResponseSchema,
        location_type: ValidationErrorLocationType = ValidationErrorLocationType.PATH,
    ):
        """
        Проверяет ответ с ошибкой валидации, если у UUID некорректная длина

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param location_type: Место, где была обнаружена ошибка валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + TitleError.INCORRECT_LENGTH + f"{input_field}")

        reason = ValidationErrorReason.INCORRECT_LENGTH_UUID.format(len_value=len(input_value))
        self.assertion_incorrect_uuid_error_response(
            input_field=input_field, input_value=input_value, actual=actual, reason=reason, location_type=location_type
        )
