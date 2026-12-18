# Library Management System

A lightweight, object-oriented library management application written in Python. The project demonstrates how to manage books, reader accounts, and borrowing operations using local text files instead of a database.

Its primary purpose is to practice object-oriented programming (OOP), abstraction, inheritance, encapsulation, static methods, file handling, and exception handling.

## Key Features

- Create reader accounts and assign library IDs.
- Register books and assign book IDs.
- Check book availability and manage book checkouts.
- Enforce a maximum of three checked-out books per reader.
- Add, update, and count book records in a text file.
- Create, update, look up, and count reader records in a text file (reader lookup currently requires a fix).
- Persist book and reader information without an external database.
- Raise exceptions for invalid operations, including unavailable books and exceeded borrowing limits.

Book returns are implemented at the method level but currently require the fixes described in **Known Limitations**.

## Installation and Execution

### Requirements

- Python 3
- Git (optional, for cloning the repository)

No third-party Python packages or database server are required.

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-directory>
```

Replace the placeholders with the actual GitHub repository URL and cloned directory name.

### 2. Prepare the project structure

Place the Python modules inside the `entity_classes/` directory because the implementation uses imports from that package.

```text
library-management-system/
├── entity_classes/
│   ├── book.py
│   ├── person.py
│   ├── reader.py
│   ├── librarian.py
│   └── file_manager.py
├── books.txt
├── readers.txt
├── main.py           # Create this using the example below
└── README.md
```

Create an empty `__init__.py` since it does not already exist. The two storage files must also exist before running the application because its current file-handling methods open them in read mode before writing.

On macOS or Linux, run the following commands from the project root:

```bash
touch entity_classes/__init__.py

touch ./{books,readers}.txt
```

These commands create missing files without overwriting existing records.

### 3. Run the application

The project currently exposes Python classes rather than a standalone command-line interface. To try the application, create a `main.py` file in the project root using the example below, then run:

```bash
python3 main.py
```

Run the script from the project root so the relative storage paths resolve correctly.

## Example Usage

The following example assumes initially empty storage files.

```python
from entity_classes.librarian import Librarian
from entity_classes.file_manager import FileManager


def main():
    try:
        # Register a reader and a book.
        reader = Librarian.create_reader_account("Ada", "Lovelace")
        book = Librarian.create_book("Introduction to Algorithms")

        # Check out the book.
        Librarian.check_out_book_for_particular_reader(book, reader)

        print(f"Reader ID: {reader.get_libraryID()}")
        print(f"Book ID: {book.get_bookID()}")
        print(f"Available: {book.check_availability()}")
        print(f"Checked-out books: {reader.get_checkedOutBooks()}")
        print(f"Total books: {FileManager.number_of_books_in_file('books.txt')}")

    except (ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
```

### Expected Output

```text
Reader ID: 1
Book ID: 1
Available: False
Checked-out books: [1, -1, -1]
Total books: 1
```

The data persists between executions. Running the registration example again with the same names may trigger a duplicate-record exception.

## Key Files

| File | Responsibility |
| --- | --- |
| `book.py` | Represents a book, its ID, current reader ID, and availability. |
| `person.py` | Defines an abstract base class for people using Python's `abc` module. |
| `reader.py` | Extends `Person` through inheritance and manages a reader's library ID and borrowing slots. |
| `librarian.py` | Coordinates account creation, book registration, checkouts, and the intended return workflow. |
| `file_manager.py` | Provides static methods for file-based record operations and reader lookup. |
| `books.txt` | Stores persistent book records. |
| `readers.txt` | Stores persistent reader records. |
| `main.py` | Optional entry point created from the example above. |

![UML Design of Library Management System Project](/UML for Library Application.png)
## File Storage Format

The application uses plain-text records with comma-separated fields, without headers.

**books.txt**

```text
1,Introduction to Algorithms,1
```

Format: `book_id,book_name,current_reader_id`

**readers.txt**

```text
1,Ada,Lovelace,[1, -1, -1]
```

Format: `library_id,name,surname,checked_out_books`

A value of `-1` represents either an available book (no current reader) or an empty borrowing slot. The reader's list has three slots, corresponding to the borrowing limit.

## Object-Oriented Design

- **Abstraction:** `Person` is an abstract base class defining the common interface for personal information.
- **Inheritance:** `Reader` inherits from `Person` and extends it with library-specific behavior.
- **Encapsulation:** Entity attributes are name-mangled with double underscores and accessed through getter and setter methods.
- **Static methods:** `Librarian` coordinates operations, while `FileManager` handles persistence without requiring class instances.
- **Exception handling:** Invalid operations raise exceptions, which can be handled by the calling application.

## Known Limitations

This is an educational project under development.

- Even though it has a service to both check-in and check-out the books in library, that progress has not been specialized with a pair of attributes: borrow_start_time and expected_returned_time. That may be part of the future work.
- IDs are assigned based on the number of stored records; deleting records can cause ID collisions. A more robust ID-generation strategy is needed whereas relational database is able to handle on UUID types, such as IDENTITY, SEQUENCE, etc.
- Duplicate detection uses substring matching rather than exact field comparison that may cause occupied space to store the same object.
- The text storage format does not escape commas in names or titles. A structured format such as JSON or properly quoted CSV would improve reliability and additionally allow to analyze the tracks of book flow.
- The reader lookup currently uses `eval()`; it should be replaced with safe parsing before reading any untrusted data. Use only trusted local storage files until it is fixed.
- Another drawback of current version of that project is lacking of functionality regarding user-friendly interface, since no interactive CLI or graphical interface is included in the current source files.
