from tkinter import *
from tkinter import messagebox
from issue_return import issue_book

root = Tk()

root.title("Issue Book")
root.geometry("400x300")

Label(
    root,
    text="Issue Book",
    font=("Arial",18)
).pack(pady=20)

Label(root,text="Student Name").pack()

student_entry = Entry(root,width=30)
student_entry.pack()

Label(root,text="Book Title").pack()

book_entry = Entry(root,width=30)
book_entry.pack()


def issue():

    issue_book(
        student_entry.get(),
        book_entry.get()
    )

    messagebox.showinfo(
        "Success",
        "Book Issued"
    )


Button(
    root,
    text="Issue",
    command=issue
).pack(pady=20)

root.mainloop()