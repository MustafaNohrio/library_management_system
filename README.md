# Library Management System

A command-line Library Management System built in Python using Object-Oriented Programming (OOP) and file handling.

*Ghulam Mustafa Nohrio — University of Sindh, Laar Campus Badin*

Built during Week 3 of my Python Fundamentals learning journey.

---

## Features

*Books*

- Add books with duplicate ID validation
- Search books by ID
- Display all books
- Remove books

*Members*

- Add members with duplicate ID validation
- Display members and their borrowed books
- Remove members

*Borrowing*

- Borrow and return books
- Check book availability
- Enforce a maximum of 3 borrowed books per member

---

## Concepts Used

- Object-Oriented Programming (OOP)
- Classes and Objects
- Constructors ("__init__")
- Class & Instance Variables
- File Handling
- CSV File Operations
- Exception Handling
- Object Composition
- Python Modules and Imports

---

## Project Structure

```
library-management-system/
├── main.py         _ program entry point, menu loop
├── library.py      _ Library class with all operations
├── book.py         _ Book class
├── member.py       _ Member class
├── books.csv       # created automatically
├── members.csv     # created automatically
├── .gitignore
└── README.md
```

Each class is stored in its own module, while "main.py" serves as the program entry point.

---

## How to Run

git clone https://github.com/MustafaNohrio/library_management_system.git
cd library-management-system
python main.py

No external libraries are required.

---

## Classes

**`Book ("book.py")`**
Stores name, author, book ID, and availability status.
`__str__` is implemented so printing a book object shows readable information.

**`Member ("member.py")`**
Stores first name, last name, member ID, and a list of borrowed book objects.
Email is generated automatically from the name.

**`Library ("library.py")`**
Contains all the logic — add, remove, search, borrow, return, display.
Saves and loads data from `books.csv` and `members.csv` using file handling.
`library_name` is a class variable shared across all Library instances.

---

## What I Learned

- Organizing a project into multiple Python modules.
- Connecting modules using Python imports.
- Saving and loading objects with CSV files.
- Converting string values back to Boolean values when reading data.
- Separating user interface ("main.py") from application logic ("library.py").

---

## Known Limitations

- Borrowed books are not yet stored in "members.csv", so borrowing history is lost after restarting the program.
- No authentication or login system.

---

## Future Improvements

- Save borrowed book IDs in "members.csv"
- Search books by title or author
- Add due dates and fines
- Replace CSV storage with SQLite
- Build a graphical user interface (GUI)

---

## Author

Ghulam Mustafa Nohrio

Computer Science Student | Python Learner | AI & ML Enthusiast

*Part of my public ML/AI learning journey — github.com/MustafaNohrio*