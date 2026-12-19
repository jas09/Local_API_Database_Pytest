import pytest
import allure
from utils.data_reader import get_delete_book_authorization_scenarios
from utils.scenario_builder import build_role_user_scenarios
from api.books_api import create_book, delete_book

@allure.feature("Delete Book")
@allure.story("Authorization")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.smoke
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_delete_book_authorization_scenarios()),
                         ids=lambda scenario: f'Testcase: {scenario["test_case"]} - User:{scenario["username"]}')
def test_delete_book_authorization(token_factory,scenario):
    token = token_factory(scenario["username"])
    admin_token = token_factory("jas")
    create_response = create_book(admin_token)
    book_id = create_response.json()["ID"]
    response = delete_book(token, book_id)
    assert response.status_code == scenario["expected_status"]
