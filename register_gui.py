from tkinter import *
from tkinter import messagebox
from auth import register_user

def create_account():

    username = username_entry.get()
    password = password_entry.get()
    role = role_var.get()

    if username == "" or password == "":
        messagebox.showerror(
            "Error",
            "All fields are required"
        )
        return

    register_user(username, password, role)

    messagebox.showinfo(
        "Success",
        "Account Created Successfully"
    )

    root.destroy()


root = Tk()

root.title("Register")
root.geometry("400x350")

Label(
    root,
    text="Create Account",
    font=("Arial", 18)
).pack(pady=20)

Label(root, text="Username").pack()

username_entry = Entry(root, width=30)
username_entry.pack(pady=5)

Label(root, text="Password").pack()

password_entry = Entry(root, show="*", width=30)
password_entry.pack(pady=5)

Label(root, text="Role").pack()

role_var = StringVar()
role_var.set("student")

Radiobutton(
    root,
    text="Student",
    variable=role_var,
    value="student"
).pack()

Radiobutton(
    root,
    text="Admin",
    variable=role_var,
    value="admin"
).pack()

Button(
    root,
    text="Create Account",
    command=create_account,
    width=20
).pack(pady=20)

root.mainloop()