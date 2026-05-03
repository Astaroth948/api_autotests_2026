from http import HTTPStatus

import allure
import pytest
from allure_commons.types import Severity

from api_course.users.api import UsersApi
from api_course.users.schema.request import CreateUserRequestSchema
from api_course.users.schema.response import GetUserResponseSchema
from testdata.allure.epics import AllureEpic
from testdata.allure.stories import AllureStory
from testdata.allure.text import HttpMethod, TitleAction, TitleCheck, TitleEntity
from tools.fakers import fake


@pytest.mark.post
@pytest.mark.users
@pytest.mark.regression
@allure.epic(AllureEpic.USERS)
@allure.parent_suite(AllureEpic.USERS)
@allure.feature(HttpMethod.POST)
@allure.suite(HttpMethod.POST)
@allure.story(AllureStory.POSITIVE)
@allure.sub_suite(AllureStory.POSITIVE)
class TestUsersPostPositive:
    @allure.severity(Severity.BLOCKER)
    @allure.title(TitleAction.CREATING + TitleEntity.A_USER + TitleCheck.WITH_CORRECT_DATA)
    @pytest.mark.parametrize("domain", ["mail.ru", "gmail.com", "example.com"])
    def test_create_user_with_correct_data(self, domain: str, public_users_api: UsersApi, private_users_api: UsersApi):
        request = CreateUserRequestSchema(email=fake.email(domain=domain))
        response = public_users_api.client.create_user_api(request=request)
        public_users_api.assertions.status_code(actual=response.status_code, expected=HTTPStatus.OK)

        response_data = GetUserResponseSchema.model_validate_json(json_data=response.text)
        public_users_api.assertions.create_user_response(request, response_data)
        public_users_api.assertions.validate_response_json_schema(response=response, response_data=response_data)
        private_users_api.assertions.user_found(user_id=response_data.user.id, client=private_users_api.client)
