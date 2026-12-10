# Milestone 3 — Software Test Plan
## Library Borrowing Management System

**Course:** IT-TESTQUA31 — Final Project  
**Student:** Kurt Ethan Efe  
**Organization:** University of Cebu Lapu-Lapu and Mandaue Library  
**Project repository:** https://github.com/omskurt11/tqa-fp-library  
**Milestone:** M3 — Test Plan, Test Cases, and Requirements Traceability Matrix  
**Prepared:** December 10, 2026

---

## Fixes from feedback

| Feedback item | What we changed | Where (file, page, or commit link) |
|---|---|---|
| Feedback not yet released | Milestone 2 feedback has not been released on UCedusphere. No feedback corrections can be made yet. Review the feedback when it becomes available and address any required changes in the next milestone. | To be updated in M4; M3 report |

## 1. Test items and scope

### Test items

The test effort covers the Library Borrowing Management System and the requirements documented in `docs/requirements.md`.

| Test item / feature | Requirement IDs | Included checks |
|---|---|---|
| Login and account validation | REQ-F01, REQ-NF02 | Valid login, incorrect password, missing fields, username length limits |
| Role-based access | REQ-F02 | Student and Librarian/Admin permissions |
| Book management | REQ-F03 | Add, view, update, delete, required fields, unique ISBN |
| Student management | REQ-F04 | Add, view, update, delete, unique School ID and required fields |
| Borrowing | REQ-F05, REQ-F08 | Registered student, available book, transaction creation, due-date calculation |
| Returns | REQ-F06 | Return processing, transaction status, book availability, duplicate return prevention |
| Book search | REQ-F07 | Search by title, author, ISBN, and no-result handling |
| Borrowing history | REQ-F09 | Correct history fields and student data isolation |
| Overdue handling | REQ-F10 | Unreturned transactions past the due date |
| Performance and validation | REQ-NF01, REQ-NF02 | Load-time target and understandable input validation |
| JSON API | Related functional requirements | GET and POST endpoint behavior, response status, JSON structure, validation and authorization |

### In scope

- The requirements listed above and their corresponding test cases in `docs/test-cases.xlsx`.
- The Flask application, SQLite database, user interface, and JSON API endpoints developed for this project.
- Positive, negative, and boundary-value testing.
- Functional, non-functional, manual, and automated testing.
- Local testing with fictional accounts and sample records only.

### Out of scope

- Testing the live production systems or internal network of the University of Cebu.
- Connecting to or changing the university's actual library database.
- Using real student personal information or real account passwords.
- Payment, fines, barcode/RFID hardware, email notifications, and other features not included in the approved project requirements.
- Formal penetration testing or a full-scale load test beyond the stated local performance target.

## 2. Test levels

| Test level | Purpose and approach | Example for this project |
|---|---|---|
| Unit testing | Test individual functions or modules in isolation using Python unit tests and controlled test data. | Check due-date calculation, input validation, and overdue-status logic. |
| Integration/API testing | Check that application components work together and that API requests correctly interact with the database. Use Postman for API requests. | Submit a book through a POST endpoint, then retrieve it through a GET endpoint and confirm it is stored. |
| System testing | Test the complete running application against the requirements using end-to-end workflows. Use browser-based manual tests and Robot Framework UI automation. | Log in, borrow an available book, return it, and verify its status and availability. |
| Acceptance testing | Check that the completed system supports the agreed library borrowing tasks and meets the measurable acceptance criteria. The student tester will execute the acceptance checklist because this is a solo project. | Confirm that an authorized librarian can manage books and process borrowing and returns, and that a student can view their own history. |

## 3. Test types

| Test type | What will be checked | Method and tools |
|---|---|---|
| Functional | Login, roles, book/student records, borrowing, returns, search, due dates, history, and overdue status. | Manual browser tests; Python unit tests; Robot Framework for selected UI cases. |
| Non-functional — performance | Home page and book list load within 3 seconds with up to 50 book records on the local lab PC. | Manual timing with browser developer tools or a stopwatch; record five runs. |
| Non-functional — usability/accessibility | Clear validation messages, visible keyboard focus, keyboard navigation, and understandable page layout. | Manual heuristic and keyboard checks. |
| Non-functional — responsiveness | Main content remains usable at desktop and 375-pixel mobile viewport widths. | Manual browser resizing and inspection. |
| Non-functional — basic security | Role restrictions, rejection of invalid login, and protection against unauthorized management actions. | Manual negative tests and selected automated UI tests. |
| API | JSON response status, content type, fields, successful creation, validation, and access control. | Postman collections; manual review of request and response data. |
| Regression | Previously passed tests are repeated after a defect is fixed or code is changed. | Re-run relevant manual, unit, Robot Framework, and Postman tests. |

## 4. Test environment

The following environment is the planned local test environment. Record the actual installed version numbers in the test execution evidence before running the tests; do not assume version numbers that have not been checked.

| Component | Planned environment |
|---|---|
| Operating system | Microsoft Windows 10 or Windows 11 on the student's development computer; record the exact Windows version/build used. |
| Runtime | Python 3; record the exact version using `py --version`. |
| Web framework | Flask 3.x as specified in `app/requirements.txt`; record the installed version using `py -m pip show Flask`. |
| Database | SQLite; record the version used by the Python environment if required. |
| Browser | Google Chrome; record the exact version from Chrome About. |
| UI automation | Robot Framework and the selected browser library; install and record versions before M5 execution. |
| API testing | Postman; record the installed version before API execution. |
| Source control | Git and GitHub repository `omskurt11/tqa-fp-library`. |
| Application URL | Local Flask development server, normally `http://127.0.0.1:5000/`. |
| Test data | Fictional librarian and student accounts, fictional books, and sample borrowing transactions. No real personal data will be used. |

### Test data preparation

- Create a Librarian/Admin test account and at least one Student test account.
- Prepare book records with unique valid ISBN values and include both Available and Unavailable examples.
- Prepare student records with unique School IDs.
- Prepare borrowing transactions that are active, returned, and overdue.
- Use controlled dates for due-date and overdue tests so expected results can be checked consistently.
- Reset or restore the test database when a test changes data needed by another test.

## 5. Entry and exit criteria

### Entry criteria

Testing may begin when all of the following conditions are met:

1. The application starts locally without a startup error.
2. The feature or endpoint being tested is implemented and reachable.
3. The relevant test data and accounts are prepared.
4. The requirement and expected result for each test are documented.
5. The test environment and tool versions are recorded.
6. For API tests, the endpoint URL, request method, and required authentication details are available.

### Exit criteria

A test cycle is considered complete when all of the following conditions are met:

1. All planned test cases for that cycle have an execution status recorded as Pass, Fail, or Blocked.
2. At least 90% of executable test cases pass.
3. No open Critical or High severity defect remains in a feature being accepted.
4. Every failed or blocked test has a recorded reason and, where applicable, a linked defect or issue.
5. Every requirement in the RTM has at least one linked test case and its test status is updated after execution.
6. The test summary and supporting evidence are saved in the project repository.

A test case that has not been executed must remain **Not run**; it must not be marked Pass.

## 6. Roles and responsibilities

This is an individual project. The student performs all project and testing responsibilities.

| Member | Role | Responsibilities |
|---|---|---|
| Kurt Ethan Efe | Test lead / planner | Prepare the test plan, define scope, schedule, entry and exit criteria, and coordinate all testing activities. |
| Kurt Ethan Efe | Test designer | Create and maintain test cases, test data, and the Requirements Traceability Matrix. |
| Kurt Ethan Efe | Developer | Implement the application and correct defects identified during testing. |
| Kurt Ethan Efe | Manual tester | Execute functional, non-functional, system, and acceptance tests; record results and evidence. |
| Kurt Ethan Efe | Automation tester | Develop and run Python unit tests, Robot Framework UI tests, and Postman API tests. |
| Kurt Ethan Efe | Defect manager / report owner | Record defects, retest fixes, update test results and RTM, and prepare milestone documentation. |

## 7. Schedule

The schedule follows the remaining project milestones. Dates and task completion will be checked against the official UCedusphere activity pages.

| Milestone | Planned testing work | Expected output |
|---|---|---|
| M3 — Test plan, test cases, and RTM | Define the test approach, prepare at least 25 test cases, and link every requirement to one or more tests. | `docs/test-plan.md`, `docs/test-cases.xlsx`, `docs/rtm.xlsx`, and combined M3 PDF. |
| M4 — Unit tests and first manual test | Implement at least five unit tests, run the application, execute the first manual test cycle, and record results. | Unit test source files, test execution evidence, and updated RTM. |
| M5 — UI/API automation and non-functional testing | Implement at least eight Robot Framework UI tests, user keywords and a data-driven test; execute at least five Postman requests; perform Lighthouse, heuristic, and another non-functional check. | Robot Framework suite, Postman collection/evidence, non-functional results, and updated RTM. |
| M6 — Defects and final test summary | Create and manage GitHub Issues, fix and retest defects, close at least three fixed issues, update the RTM, and prepare the final test summary. | Issue links, retest evidence, final RTM, and test summary. |

## 8. Risks and mitigation

| Risk | Possible impact | Mitigation |
|---|---|---|
| Application features or API endpoints are not implemented when testing is scheduled. | Test cases may be blocked and the schedule may be delayed. | Prioritize requirements, implement features in small increments, and mark unavailable tests Blocked rather than recording a false pass. |
| Test data is inconsistent or reused between test cases. | Results may be unreliable, especially for book availability, borrowing, and returns. | Use clearly identified fictional test records, document preconditions, and reset or restore the test database when needed. |
| Automated UI tests fail because of browser, locator, or timing changes. | Automation results may be unstable or require rework. | Use stable element identifiers, explicit waits, consistent browser versions, and rerun tests after correcting the test script. |
| Only one person is responsible for development and testing. | Workload may cause missed tests or incomplete documentation. | Use a checklist, follow the milestone schedule, keep test artifacts in `docs/`, and review the RTM before each submission. |
| The local test machine or internet connection becomes unavailable. | Testing, package installation, or GitHub submission may be delayed. | Keep local backups and committed work, prepare test data in advance, and push changes regularly when connectivity is available. |
| Requirements or instructor feedback changes after M3. | Existing tests or traceability links may become outdated. | Review new feedback at each milestone, update requirement and test case references, and record changes in the next milestone report. |

---

## Test plan maintenance

This test plan will be updated if project requirements, application features, test tools, or the instructor's feedback changes. Test execution results will be recorded in the test case spreadsheet and reflected in `docs/rtm.xlsx`. All test results must be supported by actual execution evidence.
