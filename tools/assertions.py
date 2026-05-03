from typing import Any, Sized

import allure
from httpx import Response
from pydantic import BaseModel

from testdata.allure.text import TitleAction, TitleCheck, TitleEntity
from tools.json_schema import validate_json_schema
from tools.logger import get_logger

INCORRECT_VALUE = "Некорректное значение "
EXPECTED_VALUE = "Ожидаемое значение: "
ACTUAL_VALUE = "Фактическое значение: "

logger = get_logger("BASE_ASSERTIONS")


class Assertions:
    """
    Класс для базовых проверок ошибок.
    """

    @allure.step(TitleAction.CHECK_VALUE + TitleEntity.A_STATUS_CODE + TitleCheck.EQUAL + "{expected}")
    def status_code(self, actual: int, expected: int):
        """
        Проверяет, что фактический статус-код ответа соответствует ожидаемому.

        :param actual: Фактический статус-код ответа.
        :param expected: Ожидаемый статус-код.
        :raises AssertionError: Если статус-коды не совпадают.
        """
        logger.info(TitleAction.CHECK_VALUE + TitleEntity.A_STATUS_CODE + TitleCheck.EQUAL + f"{expected}")

        assert actual == expected, (
            f'{INCORRECT_VALUE}{TitleEntity.A_STATUS_CODE}\n' f'{EXPECTED_VALUE}{expected}. ' f'{ACTUAL_VALUE}{actual}'
        )

    @allure.step(TitleAction.CHECK_VALUE + "{name} " + TitleCheck.EQUAL + "{expected}")
    def equal(self, actual: Any, expected: Any, name: str):
        """
        Проверяет, что фактическое значение равно ожидаемому.

        :param name: Название проверяемого значения.
        :param actual: Фактическое значение.
        :param expected: Ожидаемое значение.
        :raises AssertionError: Если фактическое значение не равно ожидаемому.
        """
        logger.info(TitleAction.CHECK_VALUE + f"{name} " + TitleCheck.EQUAL + f"{expected}")

        assert actual == expected, (
            f'{INCORRECT_VALUE}"{name}"\n' f'{EXPECTED_VALUE}{expected}. ' f'{ACTUAL_VALUE}{actual}'
        )

    @allure.step(TitleAction.CHECK_VALUE + "{name} " + TitleCheck.NOT_EQUAL + "{expected}")
    def not_equal(self, actual: Any, expected: Any, name: str):
        """
        Проверяет, что фактическое значение не равно ожидаемому.

        :param name: Название проверяемого значения.
        :param actual: Фактическое значение.
        :param expected: Ожидаемое значение.
        :raises AssertionError: Если фактическое значение равно ожидаемому.
        """
        logger.info(TitleAction.CHECK_VALUE + f"{name} " + TitleCheck.NOT_EQUAL + f"{expected}")

        assert actual != expected, (
            f'{INCORRECT_VALUE}"{name}"\n' f'{EXPECTED_VALUE}{expected}. ' f'{ACTUAL_VALUE}{actual}'
        )

    @allure.step(TitleAction.CHECK_VALUE + TitleCheck.IS_TRUE + "{name}")
    def is_true(self, actual: Any, name: str):
        """
        Проверяет, что фактическое значение является истинным.

        :param name: Название проверяемого значения.
        :param actual: Фактическое значение.
        :raises AssertionError: Если фактическое значение ложно.
        """
        logger.info(TitleAction.CHECK_VALUE + TitleCheck.IS_TRUE + f"{name}")

        assert actual, (
            f'{INCORRECT_VALUE}"{name}"\n' f'{EXPECTED_VALUE}"{name} {TitleCheck.IS_TRUE}". ' f'{ACTUAL_VALUE}{actual}'
        )

    def length(self, actual: Sized, expected: Sized, name: str):
        """
        Проверяет, что длины двух объектов совпадают.

        :param name: Название проверяемого объекта.
        :param actual: Фактический объект.
        :param expected: Ожидаемый объект.
        :raises AssertionError: Если длины не совпадают.
        """
        TITLE = TitleAction.CHECK_VALUE + TitleEntity.A_LENGTH + f'"{name}"' + TitleCheck.EQUAL + f'{len(expected)}'
        with allure.step(TITLE):
            logger.info(TITLE)

            assert len(actual) == len(expected), (
                f'{INCORRECT_VALUE}{TitleEntity.A_LENGTH}"{name}"\n'
                f'{EXPECTED_VALUE}{len(expected)}. '
                f'{ACTUAL_VALUE}{len(actual)}'
            )

    def validate_response_json_schema(self, response: Response, response_data: BaseModel) -> None:
        """
        Преобразовывет ответ от сервера httpx.Response в json и
        объект модели Pydantic в json схему,
        затем передает полученные данные на валидацию json схемы.

        :param response: Ответ от сервера в виде объекта httpx.Response.
        :param response_data: Объект Pydantic модели для генерации json схемы.
        :raises jsonschema.exceptions.ValidationError: Если instance не соответствует schema.
        """
        validate_json_schema(instance=response.json(), schema=response_data.model_json_schema())
