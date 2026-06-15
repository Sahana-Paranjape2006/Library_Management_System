from tkinter import *
from tkinter import messagebox
from books import add_book

root = Tk()

root.title("Add Book")
root.geometry("400x300")

Label(
    root,
    text="Add Book",
    font=("Arial", 18)
).pack(pady=20)

Label(root, text="Title").pack()

title_entry = Entry(root, width=30)
title_entry.pack()

Label(root, text="Author").pack()

author_entry = Entry(root, width=30)
author_entry.pack()

Label(root, text="Quantity").pack()

quantity_entry = Entry(root, width=30)
quantity_entry.pack()


def save_book():

    title = title_entry.get()
    author = author_entry.get()
    quantity = quantity_entry.get()

    add_book(
        title,
        author,
        int(quantity)
    )

    messagebox.showinfo(
        "Success",
        "Book Added Successfully"
    )


Button(
    root,
    text="Save",
    command=save_book
).pack(pady=20)

root.mainloop()