import requests
from config.config_reader import API_URL
from config.resources import *
from utils.book_payload_factory import create_book_payload
from utils.logger import logger


def add_book(token, payload):
    headers = {"Authorization": f"Bearer {token}"}
    logger.info(f"ADD BOOK Request Payload: {payload}")
    response = requests.post( API_URL + ApiResources.addBook ,json=payload,headers=headers)
    logger.info(f"ADD BOOK Response: {response.status_code} | {response.text}")
    return response

def create_book(token):
    logger.info("Creating new book payload")
    payload = create_book_payload()
    logger.info(f"Payload Generated: {payload}")
    response = add_book(token,payload)
    logger.info(f"Create Book Response: {response.status_code}")
    return response

def get_book_by_name(token, author_name):
    logger.info(f"Searching books by author: {author_name}")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(API_URL + ApiResources.getBook,params={"AuthorName": author_name},headers=headers)
    logger.info(f"Get Book(By Author) - Status: {response.status_code}")
    return response

def get_book_by_ID(token, book_id):
    logger.info(f"Searching book by ID: {book_id}")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(API_URL + ApiResources.getBook,params={"ID": book_id},headers=headers)
    logger.info(f"Get Book(By ID) - Status: {response.status_code}")
    return response

def delete_book(token, book_id):
    logger.info(f"Deleting Book ID: {book_id}")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(API_URL + ApiResources.deleteBook,json={"ID": book_id},headers=headers)
    logger.info(f"Delete Book Status:{response.status_code}")
    logger.info(f"Delete Book Response:{response.text}")
    return response