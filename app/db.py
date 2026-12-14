import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "instance" / "library.db"


def get_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_db()

    connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(30) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL,
            role VARCHAR(20) NOT NULL
                CHECK(role IN ('Librarian', 'Student'))
        );

        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(150) NOT NULL,
            author VARCHAR(100) NOT NULL,
            isbn VARCHAR(13) NOT NULL UNIQUE,
            availability VARCHAR(20) NOT NULL DEFAULT 'Available'
                CHECK(availability IN ('Available', 'Unavailable'))
        );

        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            school_id VARCHAR(20) NOT NULL UNIQUE,
            full_name VARCHAR(100) NOT NULL,
            course VARCHAR(50) NOT NULL,
            year_level VARCHAR(20) NOT NULL
        );

        CREATE TABLE IF NOT EXISTS borrowing_transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            book_id INTEGER NOT NULL,
            borrow_date DATE NOT NULL,
            due_date DATE NOT NULL,
            return_date DATE,
            status VARCHAR(20) NOT NULL
                CHECK(status IN ('Borrowed', 'Returned')),
            FOREIGN KEY(student_id) REFERENCES students(student_id),
            FOREIGN KEY(book_id) REFERENCES books(book_id)
        );
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    init_db()
    print("Database tables created successfully.")
