# Library Borrowing Management System

## Project Description
A web-based system designed to manage library books, student records, borrowing transactions, and book returns.

## Organization
University of Cebu Lapu-Lapu and Mandaue Library

## Student Information
| Full Name | GitHub Username | Role |
|---|---|---|
| Kurt Ethan Efe | omskurt11 | Test Lead, Developer, Manual and Non-Functional Tester, Automation Tester |

## Technology Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- Database: SQLite
- Testing: Python unittest, Robot Framework, Postman

## Main Features
1. User Login
2. Book Management
3. Student Management
4. Book Borrowing
5. Book Returning
6. Overdue Monitoring
7. Search and Filter

## How to Run the Application

### 1. Install Python
Make sure Python is installed on your computer.

### 2. Install Dependencies
Open PowerShell in the project folder and run:

```powershell
py -m pip install -r app/requirements.txt


# Library Borrowing Management System

## Project Description
A web-based library system that manages books, student records, borrowing transactions, book returns, and overdue monitoring.

## Organization
University of Cebu Lapu-Lapu and Mandaue Library

## Student Information
| Full Name | GitHub Username | Role |
|---|---|---|
| Kurt Ethan Efe | omskurt11 | Test Lead, Developer, Manual and Non-Functional Tester, Automation Tester |

## Technology Stack
- Frontend: HTML and CSS
- Backend: Python Flask
- Database: SQLite
- Testing: Python unittest

## Main Features
1. User Login and Role-Based Access
2. Book Management
3. Student Management
4. Book Borrowing
5. Book Returning
6. Automatic 14-Day Due Date Calculation
7. Book Search and Filtering
8. Borrowing History
9. Overdue Monitoring
10. JSON API Endpoints

## Requirements
- Python 3.10 or newer
- pip
- PowerShell or Command Prompt
- A web browser

## How to Install and Run

### 1. Install Dependencies
```powershell
py -m pip install -r app/requirements.txt
```

### 2. Initialize the Database and Demo Records
```powershell
py scripts/seed.py
```

Create passwords when prompted for:
- librarian_demo
- student_demo

The seed script creates fictional demo records, including 10 students and 10 books.

### 3. Start the Application
```powershell
py -m app.app
```

### 4. Open the Application
Visit: http://127.0.0.1:5000

## Demo Accounts

| Role | Username |
|---|---|
| Librarian | librarian_demo |
| Student | student_demo |

Use the passwords created during database seeding.

## Run Unit Tests
```powershell
py -m unittest discover -s tests/unit -v
```

Expected result: 8 tests passed.

## Database
The application uses SQLite.

Database location: `app/instance/library.db`

The database is generated locally and excluded from Git.

## Security and Privacy
- All demo records use fictional information.
- Passwords are stored as hashes.
- Do not commit passwords, API keys, or database files.
- This project is intended for academic demonstration and local testing.
