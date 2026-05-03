from pydantic import BaseModel, HttpUrl


class HTTPClientSettings(BaseModel):
    """
    Описание структуры настроек HTTP клиента.
    """

    url: HttpUrl
    timeout: float

    @property
    def client_url(self) -> str:
        """
        Функция преобразует объект `HttpUrl` в строку.

        :return: URL клиента в виде строки.
        """
        return str(self.url)
