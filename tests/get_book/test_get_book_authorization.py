import pytest
import allure
from api.books_api import create_book, get_book_by_ID
from utils.data_reader import get_book_authorization_scenarios
from utils.scenario_builder import build_role_user_scenarios
from database.user_queries import get_user_by_role

@allure.feature("Get Book")
@allure.story("Authorization")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.smoke
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_book_authorization_scenarios()),
                         ids=lambda scenario: f'{scenario["test_case"]} - User: {scenario["username"]}')
def test_get_book_authorization(token_factory,scenario):
    users = get_user_by_role(scenario["role"])
    for user in users:
        token = token_factory(user["username"])
        admin_token = token_factory("jas")
        create_response = create_book(admin_token)
        book_id = create_response.json()["ID"]
        response = get_book_by_ID(token,book_id)
        assert response.status_code == scenario["expected_status"]
