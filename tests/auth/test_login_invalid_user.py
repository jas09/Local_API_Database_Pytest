import pytest
import allure
from api.auth_api import login
from utils.data_reader import get_invalid_users


@allure.feature("Authentication")
@pytest.mark.sanity
@pytest.mark.regression
@pytest.mark.parametrize("user",get_invalid_users(),
                         ids=lambda user: f'{user["test_case"]} - {user["username"]}')
def test_login_invalid_users(user):
    response = login(user["username"],user["password"])
    response_json = response.json()
    assert response.status_code == user["expected_status"]
    assert response_json["msg"] == user["expected_message"]