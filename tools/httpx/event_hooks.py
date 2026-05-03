import allure
from httpx import Request, Response

from testdata.allure.text import TitleAction, TitleEntity
from tools.curl import make_curl_from_request
from tools.logger import get_logger

logger = get_logger("HTTP_CLIENT")


def curl_event_hook(request: Request):
    """
    Event hook для автоматического прикрепления cURL команды к Allure отчету.

    :param request: HTTP-запрос, переданный в `httpx` клиент.
    """
    curl_command = make_curl_from_request(request=request)
    allure.attach(curl_command, "cURL command", allure.attachment_type.TEXT)


def log_request_event_hook(request: Request):
    """
    Функция логирует информацию об отправленном HTTP-запросе.

    :param request: Объект запроса в виде объекта httpx.Request.
    """
    logger.info(f'{TitleAction.SEND_REQUEST}{request.method}{TitleEntity.ON_URL}{request.url}')


def log_response_event_hook(response: Response):
    """
    Функция логирует информацию о полученном HTTP-ответе.

    :param response: Ответ от сервера в виде объекта httpx.Response
    """
    logger.info(
        f"{TitleAction.GET_RESPONSE}{response.status_code} {response.reason_phrase}{TitleEntity.FROM_URL}{response.url}"
    )
