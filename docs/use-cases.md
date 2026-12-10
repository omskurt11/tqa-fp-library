# Library Borrowing Management System
## Milestone 2 – Use Cases

**Organization:** University of Cebu Lapu-Lapu and Mandaue Library

## UC-01: User Login

**Actor:** Librarian/Admin or Student

**Preconditions:**
- The user has an existing account.
- The system is running.

**Main Flow:**
1. The user opens the login page.
2. The user enters a username and password.
3. The user clicks the Login button.
4. The system checks the submitted credentials.
5. The system identifies the user's role.
6. The system redirects the user to the appropriate dashboard.

**Alternative/Error Flow:**
- If the username or password is incorrect, the system displays an error message.
- If a required field is empty, the system asks the user to complete it.

**Postconditions:**
- The authenticated user can access the features allowed for their role.
- Invalid users remain on the login page.

## UC-02: Borrow a Book

**Actor:** Librarian/Admin

**Preconditions:**
- The librarian is logged in.
- The student has an existing student record.
- The requested book exists and is available.

**Main Flow:**
1. The librarian opens the borrowing page.
2. The librarian searches for and selects a student.
3. The librarian searches for and selects an available book.
4. The system records the borrowing date.
5. The system automatically calculates the due date as 14 calendar days after the borrowing date.
6. The librarian confirms the transaction.
7. The system saves the borrowing record.
8. The system changes the book's availability to unavailable.

**Alternative/Error Flow:**
- If the student record does not exist, the system displays an error.
- If the book is unavailable, the system prevents the transaction.
- If required information is missing, the system requests the missing information.

**Postconditions:**
- A borrowing transaction is saved.
- The book is marked unavailable.
- The due date is recorded.

## UC-03: Return a Book

**Actor:** Librarian/Admin

**Preconditions:**
- The librarian is logged in.
- The student has an active borrowing transaction.
- The borrowed book has not yet been returned.

**Main Flow:**
1. The librarian opens the return page.
2. The librarian searches for the borrowing transaction.
3. The system displays the borrowed book and transaction details.
4. The librarian verifies the returned book.
5. The librarian confirms the return.
6. The system updates the transaction status to Returned.
7. The system updates the book availability to Available.

**Alternative/Error Flow:**
- If no active borrowing transaction is found, the system displays a message.
- If the book has already been returned, the system prevents duplicate return processing.

**Postconditions:**
- The transaction is marked Returned.
- The book becomes available for another borrowing transaction.

