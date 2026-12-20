import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.data_reader import get_delete_same_book_twice
from api.books_api import create_book,delete_book

@allure.feature("Delete Book")
@allure.story("Delete Same Book Twice")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_delete_same_book_twice()),
                         ids=lambda scenario: f'Testcase: {scenario["test_case"]} - User:{scenario["username"]}')
def test_delete_same_book_twice(token_factory,scenario):
    token = token_factory(scenario["username"])
    create_response = create_book(token)
    book_id = create_response.json()["ID"]
    first_response = delete_book(token,book_id)
    # print(f'First_Response:{first_response.json()}')
    assert first_response.status_code == scenario["first_delete_status"]
    assert first_response.json()["msg"] == scenario["success_message"]
    second_response = delete_book(token, book_id)
    # print(f'Second_Response:{second_response.json()}')
    assert second_response.status_code == scenario["second_delete_status"]
    assert second_response.json()["msg"] == scenario["failure_message"]

