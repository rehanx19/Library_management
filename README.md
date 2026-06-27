# Library Management System

A command-line library management application built with Python. The program allows users to add, search, borrow, and return books while maintaining a transaction history through file handling.

---

## Purpose

This project was created to strengthen my understanding of:

* Python functions and modular programming
* Lists and dictionaries
* File handling
* Searching and data management
* Menu-driven application design
* Input validation and program flow

---

## Features

* Add new books to the library
* Display all available books
* Search books by ID, title, or author
* Borrow and return books
* Track book availability
* Save borrowing and returning transactions to a text file

---

## Technologies Used

* Python

---

## How It Works

Book information is stored in a list of dictionaries during program execution. Each book contains an ID, title, author, and borrowing status. Every borrowing and returning action is recorded in a text file, creating a simple transaction history.

---

## How to Run

Run the program using Python:

```bash
python library_management.py
```

Follow the on-screen menu to manage books and library transactions.

---

## Concepts Used

* Variables and user input/output
* Functions
* Lists and dictionaries
* Loops
* Conditional statements (if/else)
* File handling
* Search algorithms
* Basic data management

---

## Notes

* Book records are stored in memory while the program is running.
* Borrowing and returning activities are saved to `transaction_history.txt`.
* This project was developed to practice Python fundamentals, file handling, and structured programming.
