import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.data_reader import get_deleteBook_dbValidation_scenarios
from api.books_api import create_book,delete_book
from database.book_queries import get_book_by_ID_database


@allure.feature("Delete Book")
@allure.story("DB Validation")
@pytest.mark.db
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_deleteBook_dbValidation_scenarios()),
    ids=lambda scenario:f'{scenario["test_case"]} - User:{scenario["username"]}')
def test_delete_book_db_validation(token_factory,scenario):
    token = token_factory(scenario["username"])
    create_response = create_book(token)
    assert create_response.status_code == scenario["expected_status"]
    book_id = create_response.json()["ID"]
    delete_response = delete_book(token,book_id)
    assert delete_response.status_code == scenario["expected_status"]
    db_book = get_book_by_ID_database(book_id)
    assert db_book is None