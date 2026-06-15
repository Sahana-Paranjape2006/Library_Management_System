import sqlite3

# Database connection
conn = sqlite3.connect("database/library.db")
cursor = conn.cursor()

# Register User
def register_user(username, password, role):

    cursor.execute("""
    INSERT INTO users(username, password, role)
    VALUES (?, ?, ?)
    """, (username, password, role))

    conn.commit()

    print("User Registered Successfully")


# Login User
def login_user(username, password):

    cursor.execute("""
    SELECT * FROM users
    WHERE username=? AND password=?
    """, (username, password))

    user = cursor.fetchone()

    if user:
        print("Login Successful")
        print("Welcome", username)
    else:
        print("Invalid Username or Password")