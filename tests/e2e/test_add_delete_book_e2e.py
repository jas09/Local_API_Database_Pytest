import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.data_reader import get_add_delete_book_e2e_data
from api.books_api import create_book,delete_book
from database.book_queries import get_book_by_ID_database

@allure.feature("End To End")
@allure.story("Add Delete Book Flow")
@pytest.mark.e2e
@pytest.mark.regression
@pytest.mark.smoke
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_add_delete_book_e2e_data()),
                        ids=lambda scenario: f'{scenario["test_case"]} - User:{scenario["username"]}')
def test_add_delete_book_e2e(token_factory,scenario):
    token = token_factory(scenario["username"])
    add_response = create_book(token)
    assert add_response.status_code == scenario["add_book_status"]
    book_id = add_response.json()["ID"]
    delete_response = delete_book(token,book_id)
    assert delete_response.status_code == scenario["delete_book_status"]
    assert delete_response.json()["msg"] == scenario["delete_message"]
    db_book = get_book_by_ID_database(book_id)
    assert db_book is None