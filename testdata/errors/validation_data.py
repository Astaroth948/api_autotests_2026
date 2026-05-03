from enum import StrEnum


class ValidationErrorReason(StrEnum):
    """
    Класс для хранения текстовок поля reason у ошибки 422 UNPROCESSABLE_ENTITY.
    """

    EMAIL_WITHOUT_DELIMITER_AT = "An email address must have an @-sign."
    EMAIL_WITHOUT_DELIMITER_DOMAIN = "The part after the @-sign is not valid. It should have a period."
    EMAIL_WITH_INCORRECT_DELIMITER_DOMAIN = "The part after the @-sign contains invalid characters: '{delimiter}'."
    EMAIL_WITH_DOUBLE_DELIMITER_DOMAIN = "An email address cannot have two periods in a row."
    EMAIL_WITHOUT_LOGIN = "There must be something before the @-sign."
    EMAIL_WITHOUT_DOMAIN = "There must be something after the @-sign."
    EMAIL_TOO_LONG_LOGIN = "The email address is too long before the @-sign ({delta} too many)."
    EMAIL_TOO_LONG_SUBDOMAIN = "After the @-sign, periods cannot be separated by so many characters ({delta} too many)."
    EMAIL_TOO_LONG_DOMAIN = "The email address is too long after the @-sign ({delta} too many)."
    TOO_LONG_EMAIL = "The email address is too long ({delta} too many)."
    EMAIL_DOMAIN_WITHOUT_SLD = "An email address cannot have a period immediately after the @-sign."
    EMAIL_DOMAIN_WITHOUT_TLD = "An email address cannot end with a period."

    INCORRECT_UUID = (
        "invalid character: expected an optional prefix of `urn:uuid:` followed by [0-9a-fA-F-], found `i` at 1"
    )
    INCORRECT_LENGTH_UUID = "invalid length: expected length 32 for simple format, found {len_value}"


class ValidationErrorLocationType(StrEnum):
    """
    Класс для хранения текстовок поля location у ошибки 422 UNPROCESSABLE_ENTITY.
    """

    BODY = "body"
    QUERY = "query"
    PATH = "path"
