from issue_return import issue_book, return_book
from auth import register_user, login_user
from books import add_book, view_books, search_book, delete_book, view_recent_books, view_waiting_list

while True:

    print("\n===== Library Management System =====")
    print("1. Register")
    print("2. Login")
    print("3. Add Book")
    print("4. View Books")
    print("5. Search Book")
    print("6. Delete Book")
    print("7. Issue Book")
    print("8. Return Book")
    print("9. Recently Viewed Books")
    print("10. Waiting List")
    print("11. Exit")
    

    choice = input("Enter choice: ")

    # Register
    if choice == "1":

        username = input("Enter username: ")
        password = input("Enter password: ")
        role = input("Enter role (admin/student): ")

        register_user(username, password, role)

    # Login
    elif choice == "2":

        username = input("Enter username: ")
        password = input("Enter password: ")

        login_user(username, password)

    # Add Book
    elif choice == "3":

        title = input("Enter book title: ")
        author = input("Enter author name: ")
        quantity = int(input("Enter quantity: "))

        add_book(title, author, quantity)

    # View Books
    elif choice == "4":

        view_books()

    # Search Book
    elif choice == "5":

        title = input("Enter book title: ")

        search_book(title)

    # Delete Book
    elif choice == "6":

        book_id = int(input("Enter book ID: "))

        delete_book(book_id)
    
    # Issue Book
    elif choice == "7":

        student_name = input("Enter student name: ")
        book_title = input("Enter book title: ")

        issue_book(student_name, book_title)


# Return Book
    elif choice == "8":

        student_name = input("Enter student name: ")
        book_title = input("Enter book title: ")

        return_book(student_name, book_title)
    
    # Recently Viewed Books
    elif choice == "9":

        view_recent_books()


    # Waiting List
    elif choice == "10":

        view_waiting_list()

    # Exit
    elif choice == "11":

        print("Thank You")
        break

    else:
        print("Invalid Choice")