import os
import re
import secrets
from datetime import date, timedelta
from functools import wraps

from flask import (
    Flask, render_template, request, redirect,
    url_for, session, flash, jsonify, abort
)
from werkzeug.security import check_password_hash
from app.db import get_db, init_db

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET") or secrets.token_hex(32)


def librarian_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        if session.get("role") != "Librarian":
            abort(403)
        return function(*args, **kwargs)
    return wrapper


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


def valid_isbn(value):
    value = value.replace("-", "").replace(" ", "").upper()

    if len(value) == 10:
        if not re.fullmatch(r"[0-9]{9}[0-9X]", value):
            return False
        total = sum(
            (10 - i) * (10 if char == "X" else int(char))
            for i, char in enumerate(value)
        )
        return total % 11 == 0

    if len(value) == 13 and value.isdigit():
        total = sum(
            int(char) * (1 if i % 2 == 0 else 3)
            for i, char in enumerate(value[:12])
        )
        return (10 - total % 10) % 10 == int(value[12])

    return False


def valid_username(username):
    return bool(re.fullmatch(r"[A-Za-z0-9_]{4,30}", username))


def calculate_due_date(borrow_date):
    return borrow_date + timedelta(days=14)


@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        connection = get_db()
        user = connection.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        connection.close()

        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["user_id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.", "error")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():
    connection = get_db()

    books_count = connection.execute(
        "SELECT COUNT(*) FROM books"
    ).fetchone()[0]
    students_count = connection.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]
    borrowed_count = connection.execute(
        "SELECT COUNT(*) FROM borrowing_transactions WHERE status='Borrowed'"
    ).fetchone()[0]
    overdue_count = connection.execute("""
        SELECT COUNT(*) FROM borrowing_transactions
        WHERE status='Borrowed' AND due_date < ?
    """, (date.today().isoformat(),)).fetchone()[0]

    connection.close()

    return render_template(
        "dashboard.html",
        books_count=books_count,
        students_count=students_count,
        borrowed_count=borrowed_count,
        overdue_count=overdue_count
    )


@app.route("/books")
@login_required
def books():
    search = request.args.get("search", "").strip()
    connection = get_db()

    records = connection.execute("""
        SELECT * FROM books
        WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?
        ORDER BY title
    """, (f"%{search}%", f"%{search}%", f"%{search}%")).fetchall()

    connection.close()
    return render_template("books.html", books=records, search=search)


@app.route("/books/add", methods=["POST"])
@librarian_required
def add_book():
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    isbn = request.form.get("isbn", "").strip().replace("-", "").replace(" ", "").upper()

    if not 1 <= len(title) <= 150:
        flash("Title must contain 1 to 150 characters.", "error")
    elif not 1 <= len(author) <= 100:
        flash("Author must contain 1 to 100 characters.", "error")
    elif not valid_isbn(isbn):
        flash("Enter a valid ISBN-10 or ISBN-13.", "error")
    else:
        connection = get_db()
        try:
            connection.execute("""
                INSERT INTO books (title, author, isbn, availability)
                VALUES (?, ?, ?, 'Available')
            """, (title, author, isbn))
            connection.commit()
            flash("Book added successfully.", "success")
        except Exception:
            flash("ISBN already exists or the book could not be saved.", "error")
        finally:
            connection.close()

    return redirect(url_for("books"))


@app.route("/books/<int:book_id>/edit", methods=["POST"])
@librarian_required
def edit_book(book_id):
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    isbn = request.form.get("isbn", "").strip().replace("-", "").replace(" ", "").upper()

    if not 1 <= len(title) <= 150 or not 1 <= len(author) <= 100 or not valid_isbn(isbn):
        flash("Invalid book information. Check the title, author, and ISBN.", "error")
    else:
        connection = get_db()
        try:
            cursor = connection.execute("""
                UPDATE books SET title=?, author=?, isbn=?
                WHERE book_id=?
            """, (title, author, isbn, book_id))
            connection.commit()
            flash("Book updated." if cursor.rowcount else "Book not found.", "success")
        except Exception:
            flash("ISBN already exists or update failed.", "error")
        finally:
            connection.close()

    return redirect(url_for("books"))


@app.route("/books/<int:book_id>/delete", methods=["POST"])
@librarian_required
def delete_book(book_id):
    connection = get_db()
    try:
        connection.execute("DELETE FROM books WHERE book_id=?", (book_id,))
        connection.commit()
        flash("Book deleted if it had no borrowing history.", "success")
    except Exception:
        flash("This book has borrowing history and cannot be deleted.", "error")
    finally:
        connection.close()

    return redirect(url_for("books"))


@app.route("/students")
@librarian_required
def students():
    search = request.args.get("search", "").strip()
    connection = get_db()
    records = connection.execute("""
        SELECT * FROM students
        WHERE school_id LIKE ? OR full_name LIKE ? OR course LIKE ?
        ORDER BY full_name
    """, (f"%{search}%", f"%{search}%", f"%{search}%")).fetchall()
    connection.close()

    return render_template("students.html", students=records, search=search)


@app.route("/students/add", methods=["POST"])
@librarian_required
def add_student():
    school_id = request.form.get("school_id", "").strip()
    full_name = request.form.get("full_name", "").strip()
    course = request.form.get("course", "").strip()
    year_level = request.form.get("year_level", "").strip()

    if not 1 <= len(school_id) <= 20:
        flash("Student ID must contain 1 to 20 characters.", "error")
    elif not 2 <= len(full_name) <= 100:
        flash("Student name must contain 2 to 100 characters.", "error")
    elif not 1 <= len(course) <= 50 or not year_level:
        flash("Enter a valid course and year level.", "error")
    else:
        connection = get_db()
        try:
            connection.execute("""
                INSERT INTO students (school_id, full_name, course, year_level)
                VALUES (?, ?, ?, ?)
            """, (school_id, full_name, course, year_level))
            connection.commit()
            flash("Student added successfully.", "success")
        except Exception:
            flash("Student ID already exists or record could not be saved.", "error")
        finally:
            connection.close()

    return redirect(url_for("students"))


@app.route("/students/<int:student_id>/edit", methods=["POST"])
@librarian_required
def edit_student(student_id):
    school_id = request.form.get("school_id", "").strip()
    full_name = request.form.get("full_name", "").strip()
    course = request.form.get("course", "").strip()
    year_level = request.form.get("year_level", "").strip()

    if not 1 <= len(school_id) <= 20 or not 2 <= len(full_name) <= 100:
        flash("Invalid student ID or name.", "error")
    elif not 1 <= len(course) <= 50 or not year_level:
        flash("Enter a valid course and year level.", "error")
    else:
        connection = get_db()
        try:
            connection.execute("""
                UPDATE students
                SET school_id=?, full_name=?, course=?, year_level=?
                WHERE student_id=?
            """, (school_id, full_name, course, year_level, student_id))
            connection.commit()
            flash("Student updated.", "success")
        except Exception:
            flash("Student ID already exists or update failed.", "error")
        finally:
            connection.close()

    return redirect(url_for("students"))


@app.route("/students/<int:student_id>/delete", methods=["POST"])
@librarian_required
def delete_student(student_id):
    connection = get_db()
    try:
        connection.execute("DELETE FROM students WHERE student_id=?", (student_id,))
        connection.commit()
        flash("Student deleted if there is no borrowing history.", "success")
    except Exception:
        flash("This student has borrowing history and cannot be deleted.", "error")
    finally:
        connection.close()

    return redirect(url_for("students"))


@app.route("/borrow", methods=["GET", "POST"])
@librarian_required
def borrow():
    connection = get_db()

    if request.method == "POST":
        student_id = request.form.get("student_id", type=int)
        book_id = request.form.get("book_id", type=int)
        borrow_date_text = request.form.get("borrow_date", "")

        try:
            borrow_date = date.fromisoformat(borrow_date_text)
            student = connection.execute(
                "SELECT * FROM students WHERE student_id=?", (student_id,)
            ).fetchone()
            book = connection.execute(
                "SELECT * FROM books WHERE book_id=?", (book_id,)
            ).fetchone()

            if not student or not book:
                flash("Select an existing student and book.", "error")
            elif book["availability"] != "Available":
                flash("This book is not available.", "error")
            else:
                due_date = calculate_due_date(borrow_date)
                connection.execute("""
                    INSERT INTO borrowing_transactions
                    (student_id, book_id, borrow_date, due_date, status)
                    VALUES (?, ?, ?, ?, 'Borrowed')
                """, (student_id, book_id, borrow_date.isoformat(), due_date.isoformat()))

                connection.execute(
                    "UPDATE books SET availability='Unavailable' WHERE book_id=?",
                    (book_id,)
                )
                connection.commit()
                flash("Borrowing transaction recorded.", "success")
        except (ValueError, TypeError):
            flash("Enter a valid borrowing date and selections.", "error")

        connection.close()
        return redirect(url_for("borrow"))

    students_list = connection.execute(
        "SELECT * FROM students ORDER BY full_name"
    ).fetchall()
    books_list = connection.execute(
        "SELECT * FROM books WHERE availability='Available' ORDER BY title"
    ).fetchall()
    connection.close()

    return render_template(
        "borrow.html",
        students=students_list,
        books=books_list,
        today=date.today().isoformat()
    )


@app.route("/transactions")
@librarian_required
def transactions():
    connection = get_db()
    records = connection.execute("""
        SELECT t.*, s.full_name, s.school_id, b.title
        FROM borrowing_transactions t
        JOIN students s ON s.student_id=t.student_id
        JOIN books b ON b.book_id=t.book_id
        ORDER BY t.transaction_id DESC
    """).fetchall()
    connection.close()

    return render_template("transactions.html", transactions=records)


@app.route("/transactions/<int:transaction_id>/return", methods=["POST"])
@librarian_required
def return_book(transaction_id):
    connection = get_db()
    transaction = connection.execute("""
        SELECT * FROM borrowing_transactions
        WHERE transaction_id=?
    """, (transaction_id,)).fetchone()

    if not transaction or transaction["status"] == "Returned":
        flash("Transaction not found or book already returned.", "error")
    else:
        connection.execute("""
            UPDATE borrowing_transactions
            SET status='Returned', return_date=?
            WHERE transaction_id=?
        """, (date.today().isoformat(), transaction_id))
        connection.execute("""
            UPDATE books SET availability='Available'
            WHERE book_id=?
        """, (transaction["book_id"],))
        connection.commit()
        flash("Book returned successfully.", "success")

    connection.close()
    return redirect(url_for("transactions"))


@app.route("/history")
@librarian_required
def history():
    student_id = request.args.get("student_id", type=int)
    connection = get_db()
    students_list = connection.execute(
        "SELECT * FROM students ORDER BY full_name"
    ).fetchall()

    records = []
    if student_id:
        records = connection.execute("""
            SELECT t.*, b.title, b.isbn
            FROM borrowing_transactions t
            JOIN books b ON b.book_id=t.book_id
            WHERE t.student_id=?
            ORDER BY t.borrow_date DESC
        """, (student_id,)).fetchall()

    connection.close()
    return render_template(
        "history.html",
        students=students_list,
        records=records,
        selected_student=student_id
    )


@app.route("/overdue")
@librarian_required
def overdue():
    connection = get_db()
    records = connection.execute("""
        SELECT t.*, s.full_name, s.school_id, b.title
        FROM borrowing_transactions t
        JOIN students s ON s.student_id=t.student_id
        JOIN books b ON b.book_id=t.book_id
        WHERE t.status='Borrowed' AND t.due_date < ?
        ORDER BY t.due_date
    """, (date.today().isoformat(),)).fetchall()
    connection.close()

    return render_template("overdue.html", transactions=records)


@app.route("/api/books")
@login_required
def api_books():
    connection = get_db()
    records = connection.execute("""
        SELECT book_id, title, author, isbn, availability
        FROM books ORDER BY title
    """).fetchall()
    connection.close()

    return jsonify([dict(record) for record in records])


@app.route("/api/students/<int:student_id>/history")
@login_required
def api_student_history(student_id):
    connection = get_db()
    student = connection.execute(
        "SELECT student_id, school_id, full_name FROM students WHERE student_id=?",
        (student_id,)
    ).fetchone()

    if not student:
        connection.close()
        return jsonify({"error": "Student not found"}), 404

    records = connection.execute("""
        SELECT b.title, t.borrow_date, t.due_date, t.return_date, t.status
        FROM borrowing_transactions t
        JOIN books b ON b.book_id=t.book_id
        WHERE t.student_id=?
        ORDER BY t.borrow_date DESC
    """, (student_id,)).fetchall()
    connection.close()

    return jsonify({
        "student": dict(student),
        "history": [dict(record) for record in records]
    })


@app.errorhandler(403)
def forbidden(error):
    return render_template("error.html", message="You do not have permission to access this page."), 403


@app.errorhandler(404)
def not_found(error):
    return render_template("error.html", message="The requested page or record was not found."), 404


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
