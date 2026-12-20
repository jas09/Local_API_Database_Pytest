import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.data_reader import get_duplicate_book_scenarios
from utils.book_payload_factory import create_book_payload
from api.books_api import add_book
from database.user_queries import get_user_by_role


@allure.feature("Add Book")
@allure.story("Duplicate Book")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_duplicate_book_scenarios()),
    ids=lambda scenario: f'Testcase: {scenario["test_case"]} - User:{scenario["username"]}')
def test_add_duplicate_book(token_factory,scenario):
    users = get_user_by_role(scenario["role"])
    for user in users:
        token = token_factory(user["username"])
        payload = create_book_payload()
        first_response = add_book(token,payload)
        assert first_response.status_code == scenario["first_status"]
        second_response = add_book(token, payload)
        assert second_response.status_code == scenario["second_status"]
