# config_reader.py
from dotenv import load_dotenv
import os
from configparser import ConfigParser
load_dotenv()
config = ConfigParser()
config.read("config/properties.ini")

API_URL = config.get("API", "endpoint")
DB_HOST = config.get("SQL", "host")
DB_USER = config.get("SQL", "user")
DB_PASSWORD = os.getenv("DB_PASSWORD")
#DB_PASSWORD = config.get("SQL", "password")
DB_NAME = config.get("SQL", "database")