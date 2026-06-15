# Library Management System

## Overview

The Library Management System is a desktop-based application developed using Python, Tkinter, and SQLite. The system automates library operations such as user registration, authentication, book management, borrowing, returning, fine calculation, and borrower tracking.

The project demonstrates the practical implementation of Python programming, Object-Oriented Programming (OOP), Data Structures, Database Management Systems (DBMS), File Handling, and GUI Development.

---

## Features

### User Authentication

- User Registration
- User Login
- Admin and Student Roles
- Secure Account Management

### Book Management

- Add Books
- View Books
- Search Books
- Delete Books
- Inventory Tracking

### Library Operations

- Issue Books
- Return Books
- Due Date Management
- Fine Calculation for Late Returns

### Borrower Management

- View Borrowers
- Track Issued Books
- Return Date Monitoring

### Data Structures

- Stack for Recently Viewed Books
- Queue for Waiting List

### File Handling

- Activity Logging
- Issue and Return History

### GUI Features

- Login Screen
- Registration Screen
- Dashboard Interface
- Separate Windows for Each Operation

---

## Technologies Used

- Python
- Tkinter
- SQLite
- VS Code
- Git & GitHub

---

## Project Structure

LibraryManagementSystem/

├── login_gui.py

├── register_gui.py

├── dashboard.py

├── add_book_gui.py

├── view_books_gui.py

├── search_book_gui.py

├── issue_book_gui.py

├── return_book_gui.py

├── view_borrowers_gui.py

├── auth.py

├── books.py

├── issue_return.py

├── fine.py

├── database.py

├── database/

│ └── library.db

├── logs/

│ └── activity.log

└── README.md

---

## Database Tables

### Users

Stores user credentials and roles.

Fields:

- id
- username
- password
- role

### Books

Stores book information.

Fields:

- id
- title
- author
- quantity

### Issued Books

Stores borrowing records.

Fields:

- id
- student_name
- book_title
- issue_date
- return_date

---

## Workflow

### Registration

1. User opens the application.
2. User selects Register.
3. User enters username, password, and role.
4. Account is created successfully.

### Login

1. User enters credentials.
2. System verifies user information.
3. Dashboard is displayed.

### Dashboard Operations

- Add Book
- View Books
- Search Book
- Delete Book
- Issue Book
- Return Book
- View Borrowers

---

## Concepts Implemented

### Python

- Functions
- Modules
- Exception Handling
- File Handling
- Modular Programming

### Object-Oriented Programming

- Encapsulation
- Modular Design

### DBMS

- CRUD Operations
- Database Connectivity
- SQL Queries
- Relational Tables

### Data Structures

- Stack
- Queue

### Software Engineering

- Authentication System
- Logging Mechanism
- Layered Architecture
- GUI-Based Workflow

---

## How to Run

1. Open the project in VS Code.

2. Ensure Python is installed.

3. Run the application:

```
py login_gui.py
```

4. Register a new account.

5. Login and access the dashboard.

---

## Future Enhancements

- Password Hashing using bcrypt
- Role-Based Access Control
- Book Reservation System
- Email Notifications
- Barcode Scanner Integration
- Cloud Database Support
- Web-Based Version using Flask or Django

---

## Learning Outcomes

This project helped in understanding:

- Python Programming
- GUI Development
- Database Management
- Data Structures
- Authentication Systems
- Software Project Architecture
- Real-World Library Operations


---

## Conclusion

The Library Management System is a complete desktop application that simplifies library operations through an interactive graphical interface. The project integrates Python programming, database management, authentication, data structures, file handling, and GUI development, making it suitable for academic projects, internships, and placement portfolios.
