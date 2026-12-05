import requests
from config.config_reader import API_URL
from config.resources import ApiResources
from utils.logger import logger


def login(username, password):
    logger.info(f"Login request for user: {username}")
    response = requests.post(API_URL + ApiResources.login,json={"username": username,"password": password})
    logger.info(f"Login response for {username}: {response.status_code}")
    return response