import allure
from httpx import Response

from api_course.courses.schema.request import (
    CreateCourseRequestSchema,
    GetCoursesQuerySchema,
    UpdateCourseRequestSchema,
)
from testdata.routes import APIRoutes
from testdata.allure.text import TitleAction, TitleEntity
from tools.httpx.api_client import APIClient


class CoursesClient(APIClient):
    """
    Клиент для работы с /api/v1/courses
    """

    @allure.step(TitleAction.GET + TitleEntity.COURSE + TitleEntity.BY_ID + "{course_id}")
    def get_course_api(self, course_id: str) -> Response:
        """
        Метод получения курса по идентификатору.

        :param course_id: Идентификатор курса.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(url=f"{APIRoutes.COURSES}/{course_id}")

    @allure.step(TitleAction.GET + TitleEntity.COURSES)
    def get_courses_api(self, query: GetCoursesQuerySchema) -> Response:
        """
        Метод получения списка курсов по идентификатору пользователя.

        :param query: Словарь `GetCoursesQuerySchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(url=APIRoutes.COURSES, params=query.model_dump(by_alias=True))

    @allure.step(TitleAction.CREATE + TitleEntity.COURSE)
    def create_course_api(self, request: CreateCourseRequestSchema) -> Response:
        """
        Метод создания курса.

        :param request: Словарь `CreateCourseRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(url=APIRoutes.COURSES, json=request.model_dump(by_alias=True, exclude_none=True))

    @allure.step(TitleAction.UPDATE + TitleEntity.COURSE + TitleEntity.BY_ID + "{course_id}")
    def update_course_api(self, course_id: str, request: UpdateCourseRequestSchema) -> Response:
        """
        Метод обновления курса по идентификатору.

        :param course_id: Идентификатор курса.
        :param request: Словарь `UpdateCourseRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.patch(
            url=f"{APIRoutes.COURSES}/{course_id}", json=request.model_dump(by_alias=True, exclude_none=True)
        )

    @allure.step(TitleAction.DELETE + TitleEntity.COURSE + TitleEntity.BY_ID + "{course_id}")
    def delete_course_api(self, course_id: str) -> Response:
        """
        Метод удаления курса по идентификатору.

        :param course_id: Идентификатор курса.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(url=f"{APIRoutes.COURSES}/{course_id}")
