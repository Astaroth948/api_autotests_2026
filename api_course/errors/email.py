import allure

from api_course.errors.schema.response import ValidationErrorResponseSchema
from api_course.errors.validation import ValidationErrorsAssertions
from testdata.errors.validation import ValidationErrors
from testdata.errors.validation_data import ValidationErrorReason
from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from testdata.allure.text import CheckEmail, TitleAction
from tools.logger import get_logger

logger = get_logger("EMAIL_ERRORS_ASSERTIONS")


class EmailErrorsAssertions(ValidationErrorsAssertions):
    """
    Класс для проверок ошибок валидации email.
    """

    def get_delta(self, actual_value: str, max_length: int) -> str:
        """
        Вычисляет разницу между фактическим количеством символов и максимальной длиной элемента email.
        Подставляет "character" или "characters" в зависимости от разницы.

        :param actual_value: Строка, для которой необходимо вычислить разницу.
        :param max_length: Максимальная длина строки.
        :return: Разница между фактическим количеством символов и максимальной длиной элемента email в виде строки.
        """
        delta = len(actual_value) - max_length
        delta_str = f"{delta} character"
        if delta > 1:
            delta_str += "s"
        return delta_str

    def assertion_incorrect_email_error_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, reason: str, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Генерирует и проверяет ошибку валидации email.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param reason: Текст ошибки валидации.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info

        expected = ValidationErrorResponseSchema(
            details=[
                ValidationErrors.get_incorrect_email_error(
                    input_field=input_field, input_value=input_value, reason=reason
                )
            ]
        )
        self.error_response(actual=actual, expected=expected)

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_DELIMITER_AT + "{input_field}")
    def without_delimiter_at_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Проверяет ответ с ошибкой валидации, если email не имеет разделителя @.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_DELIMITER_AT + f"{input_field}")

        self.assertion_incorrect_email_error_response(
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.EMAIL_WITHOUT_DELIMITER_AT,
            input_field=input_field,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_DELIMITER_DOMAIN + "{input_field}")
    def without_delimiter_domain_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Проверяет ответ с ошибкой валидации, если email не имеет разделителя доменов.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_DELIMITER_DOMAIN + f"{input_field}")

        self.assertion_incorrect_email_error_response(
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.EMAIL_WITHOUT_DELIMITER_DOMAIN,
            input_field=input_field,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITH_INCORRECT_DELIMITER_DOMAIN + "{input_field}")
    def incorrect_domain_delimiter_response(
        self,
        input_value: str,
        delimiter: str,
        actual: ValidationErrorResponseSchema,
        input_field: str = FieldsAlias.EMAIL,
    ):
        """
        Проверяет ответ с ошибкой валидации, если email имеет некорректный разделитель доменов.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITH_INCORRECT_DELIMITER_DOMAIN + f"{input_field}")

        reason = ValidationErrorReason.EMAIL_WITH_INCORRECT_DELIMITER_DOMAIN.format(delimiter=delimiter)
        self.assertion_incorrect_email_error_response(
            input_value=input_value, actual=actual, reason=reason, input_field=input_field
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITH_DOUBLE_DELIMITER_DOMAIN + "{input_field}")
    def double_domain_delimiter_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Проверяет ответ с ошибкой валидации, если email имеет двойной разделитель доменов.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITH_DOUBLE_DELIMITER_DOMAIN + f"{input_field}")

        self.assertion_incorrect_email_error_response(
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.EMAIL_WITH_DOUBLE_DELIMITER_DOMAIN,
            input_field=input_field,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_LOGIN + "{input_field}")
    def without_login_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Проверяет ответ с ошибкой валидации, если email не имеет части с логином.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_LOGIN + f"{input_field}")

        self.assertion_incorrect_email_error_response(
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.EMAIL_WITHOUT_LOGIN,
            input_field=input_field,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_DOMAIN + "{input_field}")
    def without_domain_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Проверяет ответ с ошибкой валидации, если email не имеет части с доменом.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.WITHOUT_DOMAIN + f"{input_field}")

        self.assertion_incorrect_email_error_response(
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.EMAIL_WITHOUT_DOMAIN,
            input_field=input_field,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_LOGIN + "{input_field}")
    def too_long_login_response(
        self,
        input_value: str,
        actual: ValidationErrorResponseSchema,
        input_field: str = FieldsAlias.EMAIL,
        max_length: int = FieldsLength.MAX_EMAIL_LOGIN,
    ):
        """
        Проверяет ответ с ошибкой валидации, если email имеет слишком длинную часть с логином.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :param max_length: Максимальная длина логина.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_LOGIN + f"{input_field}")

        login = input_value.split(sep='@')[0]
        delta = self.get_delta(actual_value=login, max_length=max_length)
        reason = ValidationErrorReason.EMAIL_TOO_LONG_LOGIN.format(delta=delta)
        self.assertion_incorrect_email_error_response(
            input_value=input_value, actual=actual, reason=reason, input_field=input_field
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_SUBDOMAIN + "{input_field}")
    def too_long_subdomain_response(
        self,
        input_value: str,
        actual: ValidationErrorResponseSchema,
        input_field: str = FieldsAlias.EMAIL,
        max_length: int = FieldsLength.MAX_EMAIL_SUBDOMAIN,
    ):
        """
        Проверяет ответ с ошибкой валидации, если email имеет слишком длинную часть с поддоменом.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :param max_length: Максимальная длина поддомена.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_SUBDOMAIN + f"{input_field}")

        failed_subdomain = False
        domain = input_value.split(sep='@')[1]
        subdomains = domain.split(sep='.')
        for subdomain in subdomains:
            if len(subdomain) > max_length:
                failed_subdomain = True
                delta = self.get_delta(actual_value=subdomain, max_length=max_length)
                reason = ValidationErrorReason.EMAIL_TOO_LONG_SUBDOMAIN.format(delta=delta)
                self.assertion_incorrect_email_error_response(
                    input_value=input_value, actual=actual, reason=reason, input_field=input_field
                )
                break
        assert failed_subdomain, f'В email "{input_value}" нет поддоменов с длиной больше {max_length}'

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_DOMAIN + "{input_field}")
    def too_long_domain_response(
        self,
        input_value: str,
        actual: ValidationErrorResponseSchema,
        input_field: str = FieldsAlias.EMAIL,
        max_length: int = FieldsLength.MAX_EMAIL_DOMAIN,
    ):
        """
        Проверяет ответ с ошибкой валидации, если email имеет слишком длинную часть с доменом.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :param max_length: Максимальная длина домена.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_DOMAIN + f"{input_field}")

        domain = input_value.split(sep='@')[1]
        delta = self.get_delta(actual_value=domain, max_length=max_length)
        reason = ValidationErrorReason.EMAIL_TOO_LONG_DOMAIN.format(delta=delta)
        self.assertion_incorrect_email_error_response(
            input_value=input_value, actual=actual, reason=reason, input_field=input_field
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_EMAIL + "{input_field}")
    def too_long_email_response(
        self,
        input_value: str,
        actual: ValidationErrorResponseSchema,
        input_field: str = FieldsAlias.EMAIL,
        max_length: int = FieldsLength.MAX_EMAIL,
    ):
        """
        Проверяет ответ с ошибкой валидации, если email длиннее допустимого значения.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :param max_length: Максимальная длина email.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.TOO_LONG_EMAIL + f"{input_field}")

        delta = self.get_delta(actual_value=input_value, max_length=max_length)
        reason = ValidationErrorReason.TOO_LONG_EMAIL.format(delta=delta)
        self.assertion_incorrect_email_error_response(
            input_value=input_value, actual=actual, reason=reason, input_field=input_field
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.DOMAIN_WITHOUT_SLD + "{input_field}")
    def domain_without_sld_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Проверяет ответ с ошибкой валидации, если email не имеет домена второго уровня.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.DOMAIN_WITHOUT_SLD + f"{input_field}")

        self.assertion_incorrect_email_error_response(
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.EMAIL_DOMAIN_WITHOUT_SLD,
            input_field=input_field,
        )

    @allure.step(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.DOMAIN_WITHOUT_TLD + "{input_field}")
    def domain_without_tld_response(
        self, input_value: str, actual: ValidationErrorResponseSchema, input_field: str = FieldsAlias.EMAIL
    ):
        """
        Проверяет ответ с ошибкой валидации, если email не имеет домена верхнего уровня.

        :param input_value: Значение поля с ошибкой валидации.
        :param actual: Ответ от API с ошибкой валидации, который необходимо проверить.
        :param input_field: Название поля с ошибкой валидации.
        :raises AssertionError: Если фактический ответ не соответствует ожидаемому.
        """
        logger.info(TitleAction.CHECK_ERROR_RESPONSE + CheckEmail.DOMAIN_WITHOUT_TLD + f"{input_field}")

        self.assertion_incorrect_email_error_response(
            input_value=input_value,
            actual=actual,
            reason=ValidationErrorReason.EMAIL_DOMAIN_WITHOUT_TLD,
            input_field=input_field,
        )
