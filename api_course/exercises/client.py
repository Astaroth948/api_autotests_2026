import allure
from httpx import Response

from api_course.exercises.schema.request import (
    CreateExerciseRequestSchema,
    GetExercisesQuerySchema,
    UpdateExerciseRequestSchema,
)
from testdata.routes import APIRoutes
from testdata.allure.text import TitleAction, TitleEntity
from tools.httpx.api_client import APIClient


class ExercisesClient(APIClient):
    """
    Клиент для работы с /api/v1/exercises
    """

    @allure.step(TitleAction.GET + TitleEntity.EXERCISES)
    def get_exercises_api(self, query: GetExercisesQuerySchema) -> Response:
        """
        Метод получения списка заданий по идентификатору курса.

        :param query: Словарь `GetExercisesQuerySchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(url=APIRoutes.EXERCISES, params=query.model_dump(by_alias=True))

    @allure.step(TitleAction.GET + TitleEntity.EXERCISE + TitleEntity.BY_ID + "{exercise_id}")
    def get_exercise_api(self, exercise_id: str) -> Response:
        """
        Метод получения задания по идентификатору.

        :param exercise_id: Идентификатор задания.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(url=f"{APIRoutes.EXERCISES}/{exercise_id}")

    @allure.step(TitleAction.CREATE + TitleEntity.EXERCISE)
    def create_exercise_api(self, request: CreateExerciseRequestSchema) -> Response:
        """
        Метод создания задания.

        :param request: Словарь `CreateExerciseRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(url=APIRoutes.EXERCISES, json=request.model_dump(by_alias=True, exclude_none=True))

    @allure.step(TitleAction.UPDATE + TitleEntity.EXERCISE + TitleEntity.BY_ID + "{exercise_id}")
    def update_exercise_api(self, exercise_id: str, request: UpdateExerciseRequestSchema) -> Response:
        """
        Метод обновления задания по идентификатору.

        :param exercise_id: Идентификатор задания.
        :param request: Словарь `UpdateExerciseRequestSchema`.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.patch(
            url=f"{APIRoutes.EXERCISES}/{exercise_id}", json=request.model_dump(by_alias=True, exclude_none=True)
        )

    @allure.step(TitleAction.DELETE + TitleEntity.EXERCISE + TitleEntity.BY_ID + "{exercise_id}")
    def delete_exercise_api(self, exercise_id: str) -> Response:
        """
        Метод удаления задания по идентификатору.

        :param exercise_id: Идентификатор задания.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(url=f"{APIRoutes.EXERCISES}/{exercise_id}")
