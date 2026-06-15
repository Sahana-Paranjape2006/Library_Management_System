import sqlite3
from collections import deque
# Database connection
# Stack for recently viewed books
recent_books = []

# Queue for waiting list
waiting_list = deque()
conn = sqlite3.connect("database/library.db")

cursor = conn.cursor()


# Add Book
def add_book(title, author, quantity):

    cursor.execute("""
    INSERT INTO books(title, author, quantity)
    VALUES (?, ?, ?)
    """, (title, author, quantity))

    conn.commit()

    print("Book Added Successfully")


# View Books
def view_books():

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    print("\n===== BOOK LIST =====")

    for book in books:
        print(book)


# Search Book
# Search Book
def search_book(title):

    cursor.execute("""
    SELECT * FROM books
    WHERE title=?
    """, (title,))

    book = cursor.fetchone()

    if book:

        # Push into stack
        recent_books.append(title)

        print("Book Found:")
        print(book)

    else:

        print("Book Not Found")

        choice = input("Do you want to join waiting list? (yes/no): ")

        if choice.lower() == "yes":

            name = input("Enter your name: ")

            waiting_list.append(name)

            print("Added To Waiting List")


# Delete Book
def delete_book(book_id):

    cursor.execute("""
    DELETE FROM books
    WHERE id=?
    """, (book_id,))

    conn.commit()

    print("Book Deleted Successfully")

# View Recently Viewed Books
def view_recent_books():

    print("\n===== RECENT BOOKS =====")

    for book in reversed(recent_books):
        print(book)

# View Waiting List
def view_waiting_list():

    print("\n===== WAITING LIST =====")

    for student in waiting_list:
        print(student)