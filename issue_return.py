import sqlite3
from datetime import datetime, timedelta
from fine import calculate_fine

# Database connection
conn = sqlite3.connect("database/library.db")

cursor = conn.cursor()


# Issue Book
def issue_book(student_name, book_title):

    # Check if book exists
    cursor.execute("""
    SELECT quantity FROM books
    WHERE title=?
    """, (book_title,))

    book = cursor.fetchone()

    if book:

        quantity = book[0]

        if quantity > 0:

            issue_date = datetime.now()

            return_date = issue_date + timedelta(days=7)

            # Insert into issued_books table
            cursor.execute("""
            INSERT INTO issued_books(
                student_name,
                book_title,
                issue_date,
                return_date
            )
            VALUES (?, ?, ?, ?)
            """, (
                student_name,
                book_title,
                str(issue_date.date()),
                str(return_date.date())
            ))

            # Reduce quantity
            cursor.execute("""
            UPDATE books
            SET quantity = quantity - 1
            WHERE title=?
            """, (book_title,))

            conn.commit()
            with open("logs/activity.log", "a") as file:
                file.write(f"{student_name} issued {book_title}\n")

            print("Book Issued Successfully")
            print("Return Date:", return_date.date())

        else:
            print("Book Out Of Stock")

    else:
        print("Book Not Found")


# Return Book
def return_book(student_name, book_title):

    cursor.execute("""
    SELECT return_date FROM issued_books
    WHERE student_name=? AND book_title=?
    """, (student_name, book_title))

    data = cursor.fetchone()

    if data:

        return_date = datetime.strptime(data[0], "%Y-%m-%d")

        today = datetime.now()

        fine = calculate_fine(data[0])

        # Increase quantity
        cursor.execute("""
        UPDATE books
        SET quantity = quantity + 1
        WHERE title=?
        """, (book_title,))

        # Delete issued record
        cursor.execute("""
        DELETE FROM issued_books
        WHERE student_name=? AND book_title=?
        """, (student_name, book_title))

        conn.commit()
        with open("logs/activity.log", "a") as file:
            file.write(f"{student_name} returned {book_title}\n")
        print("Book Returned Successfully")
        print("Fine:", fine)

    else:
        print("No Record Found")