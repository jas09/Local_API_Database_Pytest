import random
from database.db_connection import get_connection
from utils.logger import logger
# user_queries.py


def get_user_by_role(role):
    logger.info(f"Fetching role from DB: {role}")
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""SELECT username,password,role FROM users WHERE role=%s""",(role,))
    users = cursor.fetchall()
    conn.close()
    # return random.choice(users)
    return users

def get_user(username):
    logger.info(f"Fetching user from DB: {username}")
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""select username,password,role from users where username=%s""",(username,))
    user = cursor.fetchone()
    conn.close()
    return user

def get_book_by_author(author_name):
    logger.info(f"Fetching author from DB: {author_name}")
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""select ID, name, categoryCode, bookNumber, author from books where author=%s""",(author_name,))
    authors = cursor.fetchall()
    conn.close()
    return authors
