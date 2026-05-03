from enum import Enum


class AllureEpic(str, Enum):
    """
    Класс для хранения allure epic и parent_suite.
    """

    USERS = "Пользователи"
    FILES = "Файлы"
    COURSES = "Курсы"
    EXERCISES = "Задания"
    AUTHENTICATION = "Авторизация"
