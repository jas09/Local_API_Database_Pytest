import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.data_reader import get_delete_book_scenarios
from api.books_api import create_book,delete_book


@allure.feature("Delete Book")
@allure.story("Delete Existing Book")
@pytest.mark.regression
@pytest.mark.smoke
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_delete_book_scenarios()),
                         ids=lambda scenario: f'Testcase: {scenario["test_case"]} - User:{scenario["username"]}')
def test_delete_existing_book(token_factory,scenario):
    token = token_factory(scenario["username"])
    create_response = create_book(token)
    book_id = create_response.json()["ID"]
    response = delete_book(token, book_id)
    assert response.status_code == scenario["expected_status"]
    assert response.json()["msg"] == scenario["expected_message"]
