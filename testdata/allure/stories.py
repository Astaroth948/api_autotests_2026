from enum import Enum


class AllureStory(str, Enum):
    """
    Класс для хранения allure story и sub_suite.
    """

    POSITIVE = "Позитивные проверки"
    NEGATIVE = "Негативные проверки"
    VALIDATE_EMAIL = "Валидация email"
