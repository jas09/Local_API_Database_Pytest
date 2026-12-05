import random

from database.db_connection import get_connection
from utils.logger import logger

# def get_book_payload():
#     conn = get_connection()
#     cursor = conn.cursor(dictionary=True)
#     cursor.execute("""SELECT name, categoryCode, bookNumber, author FROM add_books LIMIT 1""")
#     book = cursor.fetchone()
#     conn.close()
#     return book

# Selects random row from all the records in table
def get_book_payload():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""SELECT name, categoryCode, bookNumber, author FROM add_books""")
    books = cursor.fetchall()
    conn.close()
    return random.choice(books)

def get_book_by_ID_database(book_id):
    logger.info(f"Fetching book ID from DB: {book_id}")
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""select ID, name, categoryCode, bookNumber, author from books where ID=%s""",(book_id,))
    book = cursor.fetchone()
    conn.close()
    return book