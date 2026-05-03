from typing import Any

import allure
from jsonschema import validate
from jsonschema.validators import Draft202012Validator

from tools.logger import get_logger

TITLE = "Провалидировать JSON схему"
logger = get_logger("SCHEMA_ASSERTIONS")


@allure.step(TITLE)
def validate_json_schema(instance: Any, schema: dict) -> None:
    """
    Функция проверяет, соответствует ли JSON-объект (instance) заданной JSON-схеме (schema).

    :param instance: JSON-данные, которые нужно проверить.
    :param schema: Ожидаемая JSON-schema.
    :raises jsonschema.exceptions.ValidationError: Если instance не соответствует schema.
    """
    logger.info(TITLE)

    validate(schema=schema, instance=instance, format_checker=Draft202012Validator.FORMAT_CHECKER)
