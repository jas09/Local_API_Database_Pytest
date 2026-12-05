# utilities/token_manager.py
from api.auth_api import login
from database.user_queries import get_user
from utils.logger import logger


_cache = {}

def get_token(username):
    if username not in _cache:
        logger.info(f"Token not found in cache for user: {username}")
        user = get_user(username)
        logger.info(f"Fetching credentials from DB for: {username}")
        response = login(user["username"], user["password"])
        logger.info(f"Login API status: {response.status_code}")
        assert response.status_code == 200
        _cache[username] = response.json()["access_token"]
        logger.info(f"Token cached for user: {username}")
    else:
        logger.info(f"Using cached token for user: {username}")
    return _cache[username]