from enum import StrEnum


class UnauthorizedErrors(StrEnum):
    """
    Класс для хранения текстовок ошибок 401 UNAUTHORIZED.
    """

    AUTHENTICATION_TOKEN = "Invalid or expired token"
    CREDENTIALS = "Invalid credentials"
    REFRESH_TOKEN = "Invalid or expired refresh token"
    NOT_AUTHENTICATED = "Not authenticated"


class ForbiddenErrors(StrEnum):
    """
    Класс для хранения текстовок ошибок 403 FORBIDDEN.
    """

    EMAIL_ALREADY_EXISTS = "User with email {email} already exists"


class NotFoundErrors(StrEnum):
    """
    Класс для хранения текстовок ошибок 404 NOT_FOUND.
    """

    USER = "User not found"
    FILE = "File not found"
    EXERCISE = "Exercise not found"
    COURSE = "Course not found"
