from tkinter import *
from tkinter import ttk
import sqlite3

root = Tk()

root.title("View Books")
root.geometry("700x400")

tree = ttk.Treeview(
    root,
    columns=("ID","Title","Author","Quantity"),
    show="headings"
)

tree.heading("ID", text="ID")
tree.heading("Title", text="Title")
tree.heading("Author", text="Author")
tree.heading("Quantity", text="Quantity")

tree.pack(fill=BOTH, expand=True)

conn = sqlite3.connect("database/library.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM books")

books = cursor.fetchall()

for book in books:
    tree.insert("", END, values=book)

conn.close()

root.mainloop()