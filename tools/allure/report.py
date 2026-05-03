from pydantic import DirectoryPath

from config import settings
from testdata.directories import TestDataDir
from tools.files import get_json_file, get_list_files, update_json_file


def _get_links_data_issues(data_allure_file: dict) -> tuple:
    """
    Функция получает имена и url ссылок из словаря.

    :param data_allure_file: Данные .json файла в формате dict.
    :return: Имена и url ссылок в формате tuple.
    """
    name_list = []
    url_list = []
    if 'links' in data_allure_file.keys():
        for link_data in data_allure_file['links']:
            name_list.append(link_data['name'])
            url_list.append(link_data['url'])

    return '\n\n'.join(name_list), '\n\n'.join(url_list)


def _update_status_details_test_result(data_allure_file: dict) -> dict:
    """
    Функция прописывает пустые строки в детали статуса message и trace.
    Это необходимо для кастомных категорий.

    :param data_allure_file: Данные .json файла в формате dict.
    :return: Измененный .json файл в формате dict.
    """
    message = (
        data_allure_file['statusDetails']['message']
        if 'statusDetails' in data_allure_file and 'message' in data_allure_file['statusDetails']
        else ''
    )
    trace = (
        data_allure_file['statusDetails']['trace']
        if 'statusDetails' in data_allure_file and 'trace' in data_allure_file['statusDetails']
        else ''
    )

    data_allure_file.update({'statusDetails': {'message': message, 'trace': trace}})
    return data_allure_file


def _update_status_test_result(data_allure_file: dict, links_name: str, links_url: str) -> dict:
    """
    Функция прописывает имена и url ссылок в сообщение об ошибке.
    В зависимости от настроек, меняет статусы результата теста для читаемости отчета.

    :param data_allure_file: Данные .json файла в формате dict.
    :param links_name: Строка с именами ссылок.
    :param links_url: Строка с url ссылок.
    :return: Измененный .json файл в формате dict.
    """
    data_allure_file = _update_status_details_test_result(data_allure_file=data_allure_file)
    if 'links' in data_allure_file.keys():
        status = data_allure_file['status']
        message = data_allure_file['statusDetails']['message']
        trace = data_allure_file['statusDetails']['trace']
        if status == 'passed':
            if settings.allure_settings.custom_report:
                status = 'broken'
            message = links_name
            trace = links_url
        elif status == 'failed':
            if settings.allure_settings.custom_report:
                status = 'unknown'
            message = links_name + '\n\n' + message
            trace = links_url + '\n\n' + trace
        data_allure_file.update({'status': status, 'statusDetails': {'message': message, 'trace': trace}})
    return data_allure_file



def update_tags_report(data_allure_file: dict) -> dict:
    """
    Функция преобразовывает Pytest теги в формат UPPER_SNAKE_CASE

    :param data_allure_file: Данные .json файла в формате dict.
    :return: Измененный .json файл в формате dict.
    """
    if 'labels' in data_allure_file.keys():
        list_labels = []

        for tag_data in data_allure_file['labels']:
            if tag_data['name'] == 'tag':
                tag_data['value'] = tag_data['value'].upper()
            list_labels.append(tag_data)
        data_allure_file.update({'labels': list_labels})
    return data_allure_file


def generate_custom_report(directory: DirectoryPath = TestDataDir.ALLURE_RESULTS_DIR):
    """
    Функция находит все файлы с результатами allure,
    прописывает имена и url ссылок в сообщение об ошибке где они есть.
    В зависимости от настроек, меняет статусы результатов тестов для читаемости отчета.

    :param directory: Директория поиска.
    """
    list_files = get_list_files(directory=directory, file_type='.json', name_substring='result')
    for filepath in list_files:
        data_allure_file = get_json_file(filepath=filepath)
        links_name, links_url = _get_links_data_issues(data_allure_file=data_allure_file)
        data_allure_file = _update_status_test_result(
            data_allure_file=data_allure_file, links_name=links_name, links_url=links_url
        )
        update_json_file(filepath=filepath, data=data_allure_file)


def format_tags_report(directory: DirectoryPath = TestDataDir.ALLURE_RESULTS_DIR):
    """
    Функция находит все файлы с результатами allure,
    преобразовывает Pytest теги в формат UPPER_SNAKE_CASE.

    :param directory: Директория поиска.
    """
    list_files = get_list_files(directory=directory, file_type='.json', name_substring='result')
    for filepath in list_files:
        data_allure_file = get_json_file(filepath=filepath)
        data_allure_file = update_tags_report(data_allure_file=data_allure_file)
        update_json_file(filepath=filepath, data=data_allure_file)
