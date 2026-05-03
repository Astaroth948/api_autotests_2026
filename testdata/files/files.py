from pydantic import FilePath

from testdata.directories import TestDataDir


class TestDataFiles:
    """
    Класс для хранения путей файлов.
    """

    IMAGE_1: FilePath = TestDataDir.IMAGE_DIR.joinpath("image_1.png")

    ENVIRONMENT_PROPERTIES: FilePath = TestDataDir.ALLURE_RESULTS_DIR.joinpath('environment.properties')
    CATEGORIES_JSON: FilePath = TestDataDir.ALLURE_RESULTS_DIR.joinpath('categories.json')
