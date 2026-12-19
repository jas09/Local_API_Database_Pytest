import pytest
import allure
from api.auth_api import login
from utils.data_reader import *
from database.user_queries import get_user

@allure.feature("Authentication")
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.auth
@pytest.mark.parametrize("user",get_valid_users(),ids=lambda user: f'TestCase:{user["test_case"]} - User:{user["username"]}')
def test_login_valid_user(user):
    db_user = get_user(user["username"])
    response = login(db_user["username"],db_user["password"])
    response_json = response.json()
    assert response.status_code == user["expected_status"]
    assert response_json["access_token"] != ""
    # token is a string containing non-whitespace characters.
    assert isinstance(response_json.get("access_token"), str)
    assert response_json["access_token"].strip()
    assert response_json["role"] == user["expected_role"]