from pydantic import BaseModel


class AllureSettings(BaseModel):
    """
    Описание структуры настроек allure отчета.
    """

    issue_masks: list[str] = ["UI", "API"]
    custom_report: bool = True
    clear_reports_at_start: bool = False
