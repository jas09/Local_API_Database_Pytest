import pytest
import allure
from api.books_api import get_book_by_ID
from utils.data_reader import get_book_Id_scenarios

@allure.feature("Get Book")
@allure.story("By ID")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.smoke
@pytest.mark.parametrize("scenario",get_book_Id_scenarios(),
                         ids=lambda scenario: f'{scenario["test_case"]}')
def test_get_book_by_ID(token_factory,scenario):
    token = token_factory("jas")
    response = get_book_by_ID(token, scenario["book_id"])
    response_json = response.json()
    assert response.status_code == scenario["expected_status"]
    if response.status_code == 200:
        response_json["ID"] = scenario["book_id"]
        # assert len(response_json) > 0
        # assert all(book["ID"] == scenario["book_id"]
        #            for book in response_json)
    else:
        assert response_json["Msg"] == scenario["expected_message"]