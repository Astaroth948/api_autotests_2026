from enum import StrEnum


class FieldsAlias(StrEnum):
    """
    Класс для хранения названий и алиасов полей запросов и ответов API.
    """

    TOKEN_TYPE = "tokenType"
    ACCESS_TOKEN = "accessToken"
    REFRESH_TOKEN = "refreshToken"
    PASSWORD = "password"
    EMAIL = "email"

    MAX_SCORE = "maxScore"
    MIN_SCORE = "minScore"
    PREVIEW_FILE = "previewFile"
    ESTIMATED_TIME = "estimatedTime"
    CREATED_BY_USER = "createdByUser"
    PREVIEW_FILE_ID = "previewFileId"
    CREATED_BY_USER_ID = "createdByUserId"
    EXERCISES = "exercises"

    CONTEXT = "ctx"
    MESSAGE = "msg"
    LOCATION = "loc"
    DETAILS = "detail"

    COURSES = "courses"
    ORDER_INDEX = "orderIndex"

    FILENAME = "filename"
    DIRECTORY = "directory"
    URL = "url"

    TYPE = "type"
    INPUT = "input"

    ID = "id"
    TITLE = "title"
    DESCRIPTION = "description"

    COURSE_ID = "courseId"
    EXERCISE_ID = "exerciseId"
    FILE_ID = "fileId"
    USER_ID = "userId"

    COURSE_ID_PATH = "course_id"
    EXERCISE_ID_PATH = "exercise_id"
    FILE_ID_PATH = "file_id"
    USER_ID_PATH = "user_id"

    LAST_NAME = "lastName"
    FIRST_NAME = "firstName"
    MIDDLE_NAME = "middleName"
