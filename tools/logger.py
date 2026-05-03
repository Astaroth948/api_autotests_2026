import logging


def get_logger(name: str) -> logging.Logger:
    """
    Функция создаёт объект логгера для логирования действий тестов.

    :param name: Название логируемой сущности.
    :return: Готовый к использованию объект logging.Logger.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    handler = logging.StreamHandler()
    handler.setLevel(logging.DEBUG)

    formatter = logging.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger
