from tkinter import *

root = Tk()

root.title("Dashboard")
root.geometry("500x500")

Label(
    root,
    text="Library Dashboard",
    font=("Arial", 20)
).pack(pady=20)

Button(
    root,
    text="Add Book",
    width=20,
    command=lambda: __import__("add_book_gui")
).pack(pady=10)

Button(
    root,
    text="View Books",
    width=20,
    command=lambda: __import__("view_books_gui")
).pack(pady=10)

Button(
    root,
    text="Search Book",
    width=20,
    command=lambda: __import__("search_book_gui")
).pack(pady=10)

Button(
    root,
    text="Issue Book",
    width=20,
    command=lambda: __import__("issue_book_gui")
).pack(pady=10)

Button(
    root,
    text="View Borrowers",
    width=20,
    command=lambda: __import__("view_borrowers_gui")
).pack(pady=10)


Button(
    root,
    text="Return Book",
    width=20,
    command=lambda: __import__("return_book_gui")
).pack(pady=10)

Button(
    root,
    text="Logout",
    width=20,
    command=root.destroy
).pack(pady=10)


root.mainloop()