from aenum import IntEnum, NoAlias


class FieldsLength(IntEnum):
    """
    Класс для хранения максимальных и минимальных длин полей запросов к API.
    """

    _settings_ = NoAlias

    MIN_TITLE = 1
    MIN_DESCRIPTION = 1
    MIN_FILENAME = 1
    MIN_DIRECTORY = 1
    MIN_LAST_NAME = 1
    MIN_FIRST_NAME = 1
    MIN_MIDDLE_NAME = 1
    MIN_PASSWORD = 1
    MIN_EMAIL = 1
    MIN_URL = 1
    MIN_ESTIMATED_TIME = 1

    MAX_TITLE = 250
    MAX_FILENAME = 255
    MAX_DIRECTORY = 1024
    MAX_LAST_NAME = 50
    MAX_FIRST_NAME = 50
    MAX_MIDDLE_NAME = 50
    MAX_PASSWORD = 250
    MAX_URL = 2083
    MAX_ESTIMATED_TIME = 50

    MAX_EMAIL_LOGIN = 64
    MAX_EMAIL_SUBDOMAIN = 63
    MAX_EMAIL_DOMAIN = 253
    MAX_EMAIL = 254
