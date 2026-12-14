import unittest
from datetime import date, timedelta

from app.app import valid_isbn, valid_username, calculate_due_date


class TestLibraryValidation(unittest.TestCase):

    def test_valid_isbn_13(self):
        self.assertTrue(valid_isbn("9780306406157"))

    def test_invalid_isbn_13(self):
        self.assertFalse(valid_isbn("9780306406158"))

    def test_valid_isbn_10(self):
        self.assertTrue(valid_isbn("0306406152"))

    def test_invalid_isbn(self):
        self.assertFalse(valid_isbn("12345"))

    def test_valid_username(self):
        self.assertTrue(valid_username("library_user"))

    def test_username_too_short(self):
        self.assertFalse(valid_username("abc"))

    def test_username_too_long(self):
        self.assertFalse(valid_username("a" * 31))

    def test_due_date_is_14_days_later(self):
        borrow_date = date(2026, 12, 10)
        expected_due_date = borrow_date + timedelta(days=14)

        self.assertEqual(
            calculate_due_date(borrow_date),
            expected_due_date
        )


if __name__ == "__main__":
    unittest.main()
