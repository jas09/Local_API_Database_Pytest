# conftest.py
import logging
from datetime import datetime
import os
import pytest
from utils.token_manager import get_token

# @pytest.fixture(scope="session")
# def token_factory():
#
#     cache = {}
#
#     def _get_token(username):
#         if username not in cache:
#             user = get_user(username)
#             response = login(user["username"],user["password"])
#             assert response.status_code == 200
#             cache[username] = response.json()["access_token"]
#         return cache[username]
#     return _get_token
logger = logging.getLogger(__name__)
@pytest.fixture(autouse=True)
def log_test_start(request):
    logging.info(f"STARTING TEST : {request.node.name}")
    yield
    logging.info(f"COMPLETED TEST : {request.node.name}")



@pytest.fixture(scope="session")
def token_factory():
    return get_token


def pytest_configure(config):
    os.makedirs("reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    config.option.htmlpath = (f"reports/report_{timestamp}.html")
    if hasattr(config, "_metadata"):
        config._metadata["Project"] = "Library API Framework"
        config._metadata["Tester"] = "Azharulla"
        config._metadata["Environment"] = "QA"
        config._metadata["Framework"] = "Pytest"