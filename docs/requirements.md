# Library Borrowing Management System
## Milestone 2 – System Requirements

**Student:** Kurt Ethan Efe  
**GitHub:** omskurt11  
**Organization:** University of Cebu Lapu-lapu Mandaue Library 

## 1. Functional Requirements

| Requirement ID | Description | Acceptance Criteria |
|---|---|---|
| REQ-F01 | The system shall allow registered users to log in using their username and password. | Valid credentials allow access; invalid credentials display an error message. |
| REQ-F02 | The system shall support Librarian/Admin and Student roles. | Librarians can access management features; students cannot access librarian-only features. |
| REQ-F03 | The system shall allow librarians to create, view, update, and delete book records. | All four operations work, and changes are reflected in the book list. |
| REQ-F04 | The system shall allow librarians to create, view, update, and delete student records. | All four operations work, and changes are reflected in the student list. |
| REQ-F05 | The system shall allow librarians to record book borrowing transactions for registered students. | A transaction is saved only when the student and book records exist and the book is available. |
| REQ-F06 | The system shall allow librarians to record returned books. | A successful return updates the transaction status and makes the book available again. |
| REQ-F07 | The system shall allow users to search books by title, author, or ISBN. | Matching records are displayed, and a search with no matches displays a clear message. |
| REQ-F08 | The system shall calculate a book's due date automatically. | The due date is exactly 14 calendar days after the borrowing date. |
| REQ-F09 | The system shall display the borrowing history of a selected student. | The history displays the borrowed book, borrowing date, due date, and return status. |
| REQ-F10 | The system shall identify overdue borrowing transactions. | An unreturned transaction is marked overdue when its due date is earlier than the current date. |

## 2. Non-Functional Requirements

| Requirement ID | Description | Acceptance Criteria |
|---|---|---|
| REQ-NF01 | The system shall load the home page and book list efficiently on the local lab PC. | Each page loads within 3 seconds when displaying up to 50 records under normal local testing conditions. |
| REQ-NF02 | The system shall validate user input before saving records. | Required fields, field lengths, and specified formats are checked; invalid records are rejected with an understandable error message. |

## 3. General Validation Rules

- Username: required, 4–30 characters, unique.
- Password: required, minimum 8 characters.
- Book title: required, 1–150 characters.
- Author: required, 1–100 characters.
- ISBN: required, unique, valid ISBN-10 or ISBN-13 format.
- Student ID: required, unique, 1–20 characters.
- Student name: required, 2–100 characters.
- Borrowing date: required, valid date.
- Due date: automatically calculated as 14 calendar days after borrowing.
- Return status: must be either Borrowed or Returned.

## 4. Scope and Assumptions

The system is intended for use by a librarian and registered students of the selected existing library. It will run locally on a laboratory computer using Python Flask and SQLite.

The application will use fictional student accounts and sample book records for development and testing. No real personal information will be used.
