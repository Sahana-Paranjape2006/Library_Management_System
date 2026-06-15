from tkinter import *
from tkinter import ttk
import sqlite3

root = Tk()

root.title("Borrowers")
root.geometry("800x400")

tree = ttk.Treeview(
    root,
    columns=(
        "ID",
        "Student",
        "Book",
        "Issue Date",
        "Return Date"
    ),
    show="headings"
)

tree.heading("ID", text="ID")
tree.heading("Student", text="Student")
tree.heading("Book", text="Book")
tree.heading("Issue Date", text="Issue Date")
tree.heading("Return Date", text="Return Date")

tree.pack(fill=BOTH, expand=True)

conn = sqlite3.connect("database/library.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM issued_books")

rows = cursor.fetchall()

for row in rows:
    tree.insert("", END, values=row)

conn.close()

root.mainloop()