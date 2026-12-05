import random
from database.book_queries import get_book_payload

def create_book_payload():
    payload = get_book_payload()
    payload["bookNumber"] = str(random.randint(100000, 999999))
    return payload


def get_payload(field=None, value=None, remove_field=None):
    payload = create_book_payload()
    if remove_field == "ALL":
        return {}
    if remove_field:
        payload.pop(remove_field, None)
    elif field:
        payload[field] = value
    return payload