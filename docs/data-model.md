# Library Borrowing Management System
## Milestone 2 – Data Model

**Organization:** University of Cebu Lapu-Lapu and Mandaue Library

## 1. Users Table

Stores the login accounts of Librarian/Admin and Student users.

| Field | Data Type | Validation Rules |
|---|---|---|
| user_id | INTEGER | Primary key; auto-increment |
| username | VARCHAR(30) | Required; unique; 4–30 characters |
| password_hash | VARCHAR(255) | Required; stores hashed password only |
| role | VARCHAR(20) | Required; must be Librarian/Admin or Student |

## 2. Books Table

Stores the information and availability of library books.

| Field | Data Type | Validation Rules |
|---|---|---|
| book_id | INTEGER | Primary key; auto-increment |
| title | VARCHAR(150) | Required; 1–150 characters |
| author | VARCHAR(100) | Required; 1–100 characters |
| isbn | VARCHAR(13) | Required; unique; valid ISBN-10 or ISBN-13 |
| availability | VARCHAR(20) | Required; must be Available or Unavailable |

## 3. Students Table

Stores the information of registered students.

| Field | Data Type | Validation Rules |
|---|---|---|
| student_id | INTEGER | Primary key; auto-increment |
| school_id | VARCHAR(20) | Required; unique; 1–20 characters |
| full_name | VARCHAR(100) | Required; 2–100 characters |
| course | VARCHAR(50) | Required; maximum 50 characters |
| year_level | VARCHAR(20) | Required; must contain a valid year level |

## 4. BorrowingTransactions Table

Stores book borrowing and returning records.

| Field | Data Type | Validation Rules |
|---|---|---|
| transaction_id | INTEGER | Primary key; auto-increment |
| student_id | INTEGER | Required; foreign key referencing Students.student_id |
| book_id | INTEGER | Required; foreign key referencing Books.book_id |
| borrow_date | DATE | Required; valid date |
| due_date | DATE | Required; 14 calendar days after borrow_date |
| return_date | DATE | Optional; valid date when returned |
| status | VARCHAR(20) | Required; must be Borrowed or Returned |

## 5. Table Relationships

- One student can have many borrowing transactions.
- One book can appear in many borrowing transactions over time.
- Each borrowing transaction belongs to one student and one book.
- Each username in the Users table must be unique.
- Foreign keys maintain the relationships between borrowing transactions, students, and books.

## 6. Database Rules

- A book cannot be borrowed if its availability is Unavailable.
- A student must have an existing student record before borrowing a book.
- A book must have an existing book record before it can be borrowed.
- Returning a book updates the transaction status to Returned and changes book availability to Available.
- The due date is automatically calculated as 14 calendar days after the borrowing date. This is a proposed project rule and must be confirmed with the library.

