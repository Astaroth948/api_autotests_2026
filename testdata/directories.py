from pydantic import DirectoryPath


class TestDataDir:
    """
    Класс для хранения путей директорий.
    """

    ALLURE_RESULTS_DIR: DirectoryPath = DirectoryPath('./allure-results')
    IMAGE_DIR: DirectoryPath = DirectoryPath('./testdata/files/images')

    def create_required_directories(self):
        """
        Функция создает все необходимые директории.
        """
        self.ALLURE_RESULTS_DIR.mkdir(exist_ok=True)
        self.IMAGE_DIR.mkdir(exist_ok=True)
