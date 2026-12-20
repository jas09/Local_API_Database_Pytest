import pytest
import allure
from utils.scenario_builder import build_role_user_scenarios
from utils.data_reader import get_delete_non_existing_book_scenario
from api.books_api import delete_book


@allure.feature("Delete Book")
@allure.story("Delete Non Existing Book")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.parametrize("scenario",build_role_user_scenarios(get_delete_non_existing_book_scenario()),
                         ids=lambda scenario: f'TestCase:{scenario["test_case"]} - User:{scenario["username"]}')
def test_delete_non_existing_book(token_factory,scenario):
    token = token_factory(scenario["username"])
    response = delete_book(token,scenario["book_id"])
    # print(f'Response: {response.json()}')
    assert response.status_code == scenario["expected_status"]
    assert response.json()["msg"] == scenario["expected_message"]

