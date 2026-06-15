from tkinter import *
from tkinter import messagebox
import sqlite3

def login():

    username = username_entry.get()
    password = password_entry.get()

    conn = sqlite3.connect("database/library.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username=? AND password=?
        """,
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        messagebox.showinfo(
            "Success",
            f"Welcome {username}"
        )

        root.destroy()

        import dashboard

    else:

        messagebox.showerror(
            "Error",
            "Invalid Username or Password"
        )


def register():

    import register_gui


root = Tk()

root.title("Library Login")
root.geometry("400x300")

Label(
    root,
    text="Library Management System",
    font=("Arial", 18)
).pack(pady=20)

Label(root, text="Username").pack()

username_entry = Entry(root, width=30)
username_entry.pack(pady=5)

Label(root, text="Password").pack()

password_entry = Entry(root, show="*", width=30)
password_entry.pack(pady=5)

Button(
    root,
    text="Login",
    command=login,
    width=15
).pack(pady=10)

Button(
    root,
    text="Register",
    command=register,
    width=15
).pack()

root.mainloop()