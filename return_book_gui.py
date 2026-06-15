from tkinter import *
from tkinter import messagebox
from issue_return import return_book

root = Tk()

root.title("Return Book")
root.geometry("400x300")

Label(
    root,
    text="Return Book",
    font=("Arial",18)
).pack(pady=20)

Label(root,text="Student Name").pack()

student_entry = Entry(root,width=30)
student_entry.pack()

Label(root,text="Book Title").pack()

book_entry = Entry(root,width=30)
book_entry.pack()


def return_b():

    return_book(
        student_entry.get(),
        book_entry.get()
    )

    messagebox.showinfo(
        "Success",
        "Book Returned"
    )


Button(
    root,
    text="Return",
    command=return_b
).pack(pady=20)

root.mainloop()