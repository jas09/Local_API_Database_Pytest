import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.data_reader import get_addbook_valid_authorizations
from api.books_api import add_book,create_book_payload
from database.book_queries import get_book_by_ID_database
from database.user_queries import get_user_by_role


@allure.feature("Add Book")
@allure.story("DB Validation")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_addbook_valid_authorizations()),
                         ids=lambda scenario: f'TestCase: {scenario["test_case"]} - User:{scenario["username"]}')
def test_add_book_db_validation(token_factory,scenario):
    users = get_user_by_role(scenario["role"])
    for user in users:
        token = token_factory(user["username"])
        payload = create_book_payload()
        response = add_book(token,payload)
        # print(f'Response:{response.json()}')
        assert response.status_code == 200
        book_id = response.json()["ID"]
        db_book = get_book_by_ID_database(book_id)
        # print(f'DataBase:{db_book}')
        assert db_book is not None
        assert db_book["name"] == payload["name"]
        assert db_book["author"] == payload["author"]
        assert db_book["categoryCode"] == payload["categoryCode"]
        assert db_book["bookNumber"] == payload["bookNumber"]