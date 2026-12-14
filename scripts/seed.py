import sys
from pathlib import Path
from getpass import getpass

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from werkzeug.security import generate_password_hash
from app.db import get_db, init_db


def make_isbn13(base):
    digits = [int(x) for x in base]
    total = sum(d * (1 if i % 2 == 0 else 3)
                for i, d in enumerate(digits))
    return base + str((10 - total % 10) % 10)


def main():
    init_db()

    print("Create local demo accounts.")
    print("Passwords are entered privately and are not stored in this script.")

    librarian_password = getpass("Password for librarian_demo (min 8 characters): ")
    student_password = getpass("Password for student_demo (min 8 characters): ")

    if len(librarian_password) < 8 or len(student_password) < 8:
        print("Both passwords must contain at least 8 characters.")
        return

    connection = get_db()

    users = [
        ("librarian_demo", generate_password_hash(librarian_password), "Librarian"),
        ("student_demo", generate_password_hash(student_password), "Student")
    ]

    connection.executemany("""
        INSERT OR IGNORE INTO users (username, password_hash, role)
        VALUES (?, ?, ?)
    """, users)

    students = [
        ("DEMO-001", "Alex Morgan", "BSIT", "1st Year"),
        ("DEMO-002", "Jamie Rivera", "BSCS", "2nd Year"),
        ("DEMO-003", "Taylor Cruz", "BSIT", "3rd Year"),
        ("DEMO-004", "Jordan Reyes", "BSED", "4th Year"),
        ("DEMO-005", "Casey Santos", "BSHM", "1st Year"),
        ("DEMO-006", "Riley Garcia", "BSIT", "2nd Year"),
        ("DEMO-007", "Avery Flores", "BSCS", "3rd Year"),
        ("DEMO-008", "Morgan Diaz", "BSED", "2nd Year"),
        ("DEMO-009", "Cameron Lopez", "BSIT", "4th Year"),
        ("DEMO-010", "Drew Torres", "BSHM", "3rd Year")
    ]

    connection.executemany("""
        INSERT OR IGNORE INTO students
        (school_id, full_name, course, year_level)
        VALUES (?, ?, ?, ?)
    """, students)

    book_data = [
        ("Introduction to Algorithms", "Thomas H. Cormen"),
        ("Clean Code", "Robert C. Martin"),
        ("The Pragmatic Programmer", "Andrew Hunt"),
        ("Database System Concepts", "Abraham Silberschatz"),
        ("Computer Networking", "James Kurose"),
        ("Python Crash Course", "Eric Matthes"),
        ("Artificial Intelligence", "Stuart Russell"),
        ("Operating System Concepts", "Abraham Silberschatz"),
        ("Design Patterns", "Erich Gamma"),
        ("Web Development Basics", "Fictional Author")
    ]

    books = []
    for index, (title, author) in enumerate(book_data):
        base = "97800000000" + str(index).zfill(1)
        isbn = make_isbn13(base)
        books.append((title, author, isbn, "Available"))

    connection.executemany("""
        INSERT OR IGNORE INTO books
        (title, author, isbn, availability)
        VALUES (?, ?, ?, ?)
    """, books)

    connection.commit()

    student_count = connection.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    book_count = connection.execute(
        "SELECT COUNT(*) FROM books"
    ).fetchone()[0]

    user_count = connection.execute(
        "SELECT COUNT(*) FROM users"
    ).fetchone()[0]

    connection.close()

    print("\nSeed completed.")
    print(f"Users: {user_count}")
    print(f"Students: {student_count}")
    print(f"Books: {book_count}")
    print("All sample records are fictional.")


if __name__ == "__main__":
    main()
