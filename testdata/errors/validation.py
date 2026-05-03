from api_course.errors.schema.base import ValidationErrorSchema
from testdata.errors.validation_data import ValidationErrorLocationType


class ValidationErrors:
    """
    Класс для генерации ошибок 422 UNPROCESSABLE_ENTITY.
    """

    def get_string_too_short_error(input_field: str, input_value: str, min_length: int = 1) -> ValidationErrorSchema:
        """
        Генерирует ошибку валидации, если у строки слишком короткое значение

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param min_length: Минимальная длина строки.
        :return: Словарь с ошибкой валидации в формате `ValidationErrorSchema`.
        """
        return ValidationErrorSchema(
            type="string_too_short",
            input=input_value,
            context={"min_length": min_length},
            message=f"String should have at least {min_length} character",
            location=[ValidationErrorLocationType.BODY, input_field],
        )

    def get_string_too_long_error(input_field: str, input_value: str, max_length: int = 255) -> ValidationErrorSchema:
        """
        Генерирует ошибку валидации, если у строки слишком длинное значение

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param max_length: Максимальная длина строки.
        :return: Словарь с ошибкой валидации в формате `ValidationErrorSchema`.
        """
        return ValidationErrorSchema(
            type="string_too_long",
            input=input_value,
            context={"max_length": max_length},
            message=f"String should have at most {max_length} characters",
            location=[ValidationErrorLocationType.BODY, input_field],
        )

    def get_incorrect_uuid_error(
        input_field: str, input_value: str, location_type: str, reason: str
    ) -> ValidationErrorSchema:
        """
        Генерирует ошибку валидации, если был введен некорректный UUID

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param location_type: Место, где была обнаружена ошибка валидации.
        :param reason: Текст ошибки валидации.
        :return: Словарь с ошибкой валидации в формате `ValidationErrorSchema`.
        """
        return ValidationErrorSchema(
            type="uuid_parsing",
            input=input_value,
            context={"error": reason},
            message=f"Input should be a valid UUID, {reason}",
            location=[location_type, input_field],
        )

    def get_incorrect_email_error(input_field: str, input_value: str, reason: str) -> ValidationErrorSchema:
        """
        Генерирует ошибку валидации, если был введен некорректный email

        :param input_field: Название поля с ошибкой валидации.
        :param input_value: Значение поля с ошибкой валидации.
        :param reason: Текст ошибки валидации.
        :return: Словарь с ошибкой валидации в формате `ValidationErrorSchema`.
        """
        return ValidationErrorSchema(
            type="value_error",
            input=input_value,
            context={"reason": reason},
            message=f"value is not a valid email address: {reason}",
            location=[ValidationErrorLocationType.BODY, input_field],
        )
