from enum import StrEnum

from testdata.fields.alias import FieldsAlias


class HttpMethod(StrEnum):
    """
    Класс для хранения названий HTTP методов.
    Используются в APIClient и allure feature и suite.
    """

    GET = "GET"
    POST = "POST"
    PATCH = "PATCH"
    DELETE = "DELETE"


class TitleAction(StrEnum):
    """
    Класс для хранения частей генерируемых заголовков logger, allure step и title.
    Действия, с которых начинаются все заголовки.
    """

    SEND_REQUEST = "Отправить запрос "
    GET_RESPONSE = "Получить ответ "

    CHECK = "Проверить "
    CHECK_VALUE = "Проверить, что значение "
    CHECK_CORRECT_RESPONSE = "Проверить корректность ответа: "
    CHECK_ERROR_RESPONSE = "Проверить ответ ошибки: "

    AUTHORIZE = "Авторизовать "
    AUTHORIZATION = "Авторизация "

    CREATE = "Создать "
    GET = "Получить "
    DELETE = "Удалить "
    UPDATE = "Обновить "

    CREATING = "Создание "
    GETTING = "Получение "
    DELETING = "Удаление "
    UPDATING = "Обновление "

    DEMO = " (Демонстрация работы категории для отчета)"


class TitleEntity(StrEnum):
    """
    Класс для хранения частей генерируемых заголовков logger, allure step и title.
    Сущности, над которыми совершаются действия.
    """

    COURSE = "курс "
    COURSES = "список курсов "
    EXERCISE = "задание "
    EXERCISES = "список заданий "
    FILE = "файл "
    USER = "пользователь "
    CURRENT_USER = "текущий пользователь "

    AUTH_TOKEN = "токен авторизации "
    A_AUTH_TOKEN = "токена авторизации "

    A_COURSE = "курса "
    A_COURSES = "списка курсов "
    A_EXERCISE = "задания "
    A_EXERCISES = "списка заданий "
    A_FILE = "файла "
    A_USER = "пользователя "
    A_CURRENT_USER = "текущего пользователя "

    A_STATUS_CODE = "статус-кода "
    A_LENGTH = "длины "

    ON_URL = " на url: "
    FROM_URL = " от url: "
    BY_ID = " по id "


class TitleCheck(StrEnum):
    """
    Класс для хранения частей генерируемых заголовков logger, allure step и title.
    Проверки, которые совершаются над сущностями.
    """

    WITH_CORRECT_DATA = "с корректными данными "
    WITH_INCORRECT_DATA = "с некорректными данными: "

    EQUAL = "соответствует "
    NOT_EQUAL = "не соответствует "
    IS_TRUE = "является истинным"

    PRESENCE = "наличие "
    ABSENCE = "отсутствие "

    ALL_FIELDS = "(Все поля)"
    OPTIONAL_FIELDS = "(Опциональные поля)"
    ONLY_REQUIRED_FIELDS = "(Только обязательные поля)"


class TitleError(StrEnum):
    """
    Класс для хранения частей генерируемых заголовков logger, allure step и title.
    Ошибки, которые возникают при проверках.
    """

    TOO_LONG_VALUE = "Слишком длинное значение "
    TOO_SHORT_VALUE = "Слишком короткое значение "
    INCORRECT_VALUE = "Некорректное значение "
    INCORRECT_LENGTH = "Некорректная длина значения "
    EMPTY_VALUE = "Пустое значение "
    NONEXISTENT_VALUE = "Несуществующее значение "

    INCORRECT_AUTHENTICATION_TOKEN = "Некорректный токен авторизации"
    INCORRECT_REFRESH_TOKEN = "Некорректный токен обновления"
    INCORRECT_CREDENTIALS = "Некорректные учетные данные"
    UNAUTHORIZED_USER = "Неавторизованный пользователь"

    INTERNAL_ERROR = "Внутренняя ошибка"

    VALIDATION_ERROR = "Ошибка валидации"
    A_VALIDATION_ERROR = "Ошибку валидации"


class CheckEmail(StrEnum):
    """
    Класс для хранения частей генерируемых заголовков logger, allure step и title.
    Ошибки валидации email.
    """

    WITHOUT_LOGIN = FieldsAlias.EMAIL + " без логина"
    WITHOUT_DOMAIN = FieldsAlias.EMAIL + " без домена"
    TOO_LONG_LOGIN = TitleError.TOO_LONG_VALUE + "логина в " + FieldsAlias.EMAIL
    TOO_LONG_SUBDOMAIN = TitleError.TOO_LONG_VALUE + "поддоменов в " + FieldsAlias.EMAIL
    TOO_LONG_DOMAIN = TitleError.TOO_LONG_VALUE + "домена в " + FieldsAlias.EMAIL
    TOO_LONG_EMAIL = TitleError.TOO_LONG_VALUE + FieldsAlias.EMAIL
    WITHOUT_DELIMITER_AT = FieldsAlias.EMAIL + " без разделителя @"
    WITHOUT_DELIMITER_DOMAIN = FieldsAlias.EMAIL + " без разделителя доменов"
    WITH_INCORRECT_DELIMITER_DOMAIN = FieldsAlias.EMAIL + " c некорректным разделителем доменов"
    WITH_DOUBLE_DELIMITER_DOMAIN = FieldsAlias.EMAIL + " c двойным разделителем доменов в одном месте"
    DOMAIN_WITHOUT_SLD = FieldsAlias.EMAIL + " без домена второго уровня (sld)"
    DOMAIN_WITHOUT_TLD = FieldsAlias.EMAIL + " без домена верхнего уровня (tld)"
    ALREADY_EXISTS = FieldsAlias.EMAIL + " уже существует"
