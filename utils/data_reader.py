import json

def read_json(file_path):
    with open(file_path) as file:
        return json.load(file)

login_data = "test_data/login_data.json"
addbook_validation_data = "test_data/add_book_validation_data.json"
addbook_authorization_data = "test_data/add_book_authorization_data.json"
getbook_data = "test_data/get_book_authorization.json"
getbook_by_author_data = "test_data/get_book_by_author.json"
getbook_ID_data = "test_data/get_book_by_id.json"
deleteBook_authorization_data = "test_data/delete_book_authorization.json"
deleteBook_scenarios = "test_data/delete_book_scenarios.json"
deleteBook_db_validation_data = "test_data/delete_book_db_validation.json"
add_delete_e2e_data = "test_data/add_delete_book_e2e.json"

def get_valid_users():
    return read_json(login_data)["valid_login_scenarios"]

def get_invalid_users():
    return read_json(login_data)["invalid_login_scenarios"]

def get_addbook_validation_scenarios():
    return read_json(addbook_validation_data)["add_book_scenarios"]

def get_addbook_authorization_scenarios():
    return read_json(addbook_authorization_data)["add_book_authorizations"]

def get_duplicate_book_scenarios():
    return read_json(addbook_authorization_data)["duplicate_book_scenarios"]

def get_addbook_valid_authorizations():
    return read_json(addbook_authorization_data)["add_book_valid_authorizations"]

def get_book_authorization_scenarios():
    return read_json(getbook_data)["get_book_authorization"]

def get_book_by_author_scenarios():
    return read_json(getbook_by_author_data)["author_search_scenarios"]

def get_book_Id_scenarios():
    return read_json(getbook_ID_data)["book_id_scenarios"]

def get_delete_book_authorization_scenarios():
    return read_json(deleteBook_authorization_data)["delete_book_authorization"]

def get_delete_book_scenarios():
    return read_json(deleteBook_scenarios)["delete_existing_book"]

def get_delete_non_existing_book_scenario():
    return read_json(deleteBook_scenarios)["delete_non_existing_book"]

def get_delete_same_book_twice():
    return read_json(deleteBook_scenarios)["delete_same_book_twice"]

def get_deleteBook_dbValidation_scenarios():
    return read_json(deleteBook_db_validation_data)["delete_book_db_validation"]

def get_add_delete_book_e2e_data():
    return read_json(add_delete_e2e_data)["add_delete_book_e2e"]