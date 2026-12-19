import pytest
import allure
from api.books_api import create_book, get_book_by_name
from utils.data_reader import get_book_by_author_scenarios


@allure.feature("Get Book")
@allure.story("By Author")
@pytest.mark.regression
@pytest.mark.sanity
@pytest.mark.smoke
@pytest.mark.parametrize("scenario",get_book_by_author_scenarios(),
                         ids=lambda scenario: f'{scenario["test_case"]}')
def test_get_book_authorization(token_factory,scenario):
    token = token_factory("jas")
    response = get_book_by_name(token, scenario["author"])
    response_json = response.json()
    assert response.status_code == scenario["expected_status"]
    if response.status_code == 200:
        assert len(response_json) > 0
        assert all(book["author"] == scenario["author"]
                   for book in response_json)
    else:
        assert response_json["Msg"] == scenario["expected_message"]
