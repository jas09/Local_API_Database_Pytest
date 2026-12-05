from behave import given, when, then
import random
from api.books_api import add_book
from database.book_queries import get_book_payload


@given('the user is authenticated as "{username}"')
def step_impl(context, username):
    context.token = context.get_token(username)

@given('a valid book payload is available')
def step_impl(context):
    context.book_payload = get_book_payload()


@given('a unique book number is generated')
def step_impl(context):
    context.book_payload["bookNumber"] = str(random.randint(1000, 9999))


@when('the user adds a new book')
def step_impl(context):
    context.add_response = add_book(context.token,context.book_payload)


@then('the response status code should be 200')
def step_impl(context):
    assert context.add_response.status_code == 200, f"Expected status code 200 but got {context.add_response.status_code}"


@then('a book ID should be returned')
def step_impl(context):
    response_json = context.add_response.json()
    assert "ID" in response_json, f"Book ID not found in response: {response_json}"
    context.book_id = response_json["ID"]
    print(f"Book Creation successful: "f"Book ID {context.book_id} created")
    assert context.book_id is not None, "Book ID is None"


@then('the add book response message should be "{message}"')
def step_impl(context,message):
    actual_message = context.add_response.json()["Msg"]
    assert actual_message == message, f"Expected '{message}' but got '{actual_message}'"

@then('the response status code should be {status_code:d}')
def step_impl(context, status_code):
    assert context.add_response.status_code == status_code