from database.user_queries import get_user
from api.auth_api import login
# import os
# import sys
#
# ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# sys.path.insert(0, ROOT_DIR)

from api.books_api import delete_book

token_cache = {}

def get_token(username):
    if username not in token_cache:
        user = get_user(username)
        response = login(user["username"],user["password"])
        assert response.status_code == 200
        token_cache[username] = response.json()["access_token"]
    return token_cache[username]


def before_all(context):
    with open("AllureReports/environment.properties", "w") as f:
        f.write("Environment=QA\n")
        f.write("Application=Library API\n")
        f.write("Framework=Behave\n")
        f.write("Python=3.12\n")
        f.write("OS=Windows 11\n")
        f.write("BaseURL=http://127.0.0.1:5000")


def before_scenario(context, scenario):
    print(f"\n========== STARTING: {scenario.name} ==========")

    context.token = None
    context.book_id = None
    context.book_payload = None
    context.add_response = None

    # expose token helper
    context.get_token = get_token
    if "smoke" in scenario.tags:
        print("Running smoke test")
    if "library" in scenario.tags:
        print("Running library test")


def after_scenario(context, scenario):

    print(f"\n========== COMPLETED: {scenario.name} ==========")
    print(f"Scenario Status: {scenario.status}")

    if context.book_id and context.token:

        try:
            cleanup_response = delete_book(context.token,context.book_id)
            if cleanup_response.status_code == 200:
                print(f"Cleanup successful: "f"Book ID {context.book_id} deleted")
            else:
                print(f"Cleanup failed: "f"Status Code = {cleanup_response.status_code}")

        except Exception as e:
            print(f"Cleanup failed: {e}")