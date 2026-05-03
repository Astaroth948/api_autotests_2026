from config import settings
from testdata.directories import TestDataDir
from tools.allure.report import format_tags_report, generate_custom_report
from tools.files import clear_directories


def pytest_configure(config):
    """
    Pytest hook для автоматической очистки allure отчетов
    перед запуском автотестов в зависимости от настроек.
    """
    if settings.allure_settings.clear_reports_at_start:
        clear_directories([TestDataDir.ALLURE_RESULTS_DIR])


def pytest_terminal_summary(terminalreporter, exitstatus):
    """
    Pytest hook для генерации кастомного отчета allure и
    преобразования Pytest тегов в формат UPPER_SNAKE_CASE в allure отчете.
    """
    generate_custom_report(directory=TestDataDir.ALLURE_RESULTS_DIR)
    format_tags_report(directory=TestDataDir.ALLURE_RESULTS_DIR)
