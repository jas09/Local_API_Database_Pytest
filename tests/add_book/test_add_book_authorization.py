import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.book_payload_factory import create_book_payload
from api.books_api import add_book
from utils.data_reader import get_addbook_authorization_scenarios
from database.user_queries import get_user_by_role


@allure.feature("Add Book")
@allure.story("Authorization")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.smoke
@pytest.mark.authorization
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_addbook_authorization_scenarios()),
    ids=lambda scenario: f'Testcase: {scenario["test_case"]} - User:{scenario["username"]}')
def test_add_book_authorization(token_factory,scenario):
    users = get_user_by_role(scenario["role"])
    for user in users:
        token = token_factory(user["username"])
        payload = create_book_payload()
        response = add_book(token,payload)
        assert response.status_code == scenario["expected_status"]