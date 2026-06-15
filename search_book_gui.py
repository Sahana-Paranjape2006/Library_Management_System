from tkinter import *
from tkinter import messagebox
import sqlite3

root = Tk()

root.title("Search Book")
root.geometry("500x300")

Label(
    root,
    text="Search Book",
    font=("Arial",18)
).pack(pady=20)

Label(root,text="Book Title").pack()

title_entry = Entry(root,width=30)
title_entry.pack()


result_label = Label(root,text="")
result_label.pack(pady=20)


def search():

    title = title_entry.get()

    conn = sqlite3.connect("database/library.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM books WHERE title=?",
        (title,)
    )

    book = cursor.fetchone()

    conn.close()

    if book:

        result_label.config(
            text=f"ID:{book[0]} | {book[1]} | Qty:{book[3]}"
        )

    else:

        result_label.config(
            text="Book Not Found"
        )


Button(
    root,
    text="Search",
    command=search
).pack(pady=10)

root.mainloop()