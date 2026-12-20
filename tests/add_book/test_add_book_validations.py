import pytest
import allure
from utils.data_reader import get_addbook_validation_scenarios
from api.books_api import add_book
from utils.book_payload_factory import get_payload


@allure.feature("Add Book")
@allure.story("Payload Validation")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.smoke
@pytest.mark.parametrize("scenario",get_addbook_validation_scenarios(),
                         ids=lambda scenario: f'TestCase:{scenario["test_case"]} - User:{scenario["username"]}')
def test_add_book_validations(token_factory,scenario):
    token = token_factory(scenario["username"])
    payload = get_payload(field=scenario.get("field"),
                          value=scenario.get("value"),
                          remove_field=scenario.get("remove_field"))
    response = add_book(token,payload)
    response_json = response.json()
    assert response.status_code == scenario["expected_status"]
    assert response_json["Msg"] == scenario["expected_message"]