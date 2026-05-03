from httpx import Client

from config import settings
from tools.httpx.event_hooks import curl_event_hook, log_request_event_hook, log_response_event_hook


def get_public_http_client() -> Client:
    """
    Функция создаёт экземпляр httpx.Client с базовыми настройками.

    :return: Готовый к использованию объект httpx.Client.
    """
    return Client(
        timeout=settings.http_client_settings.timeout,
        base_url=settings.http_client_settings.client_url,
        event_hooks={"request": [curl_event_hook, log_request_event_hook], "response": [log_response_event_hook]},
    )
