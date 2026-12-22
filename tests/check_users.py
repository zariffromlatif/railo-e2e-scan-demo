"""Standard-library checks, so they can run where pytest is not installed."""
import os
import sqlite3
import unittest

os.environ.setdefault("DB_PASSWORD", "test-only")

import users  # noqa: E402


class FindUser(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("CREATE TABLE users (id TEXT, name TEXT, email TEXT)")
        self.conn.execute("INSERT INTO users VALUES ('u1', 'Ada', 'ada@example.com')")

    def test_find_user_returns_the_row(self):
        self.assertEqual(users.find_user(self.conn.cursor(), "u1")[:2], ("u1", "Ada"))

    def test_find_by_email_returns_the_row(self):
        self.assertEqual(users.find_by_email(self.conn.cursor(), "ada@example.com")[1], "Ada")

    def test_reset_code_has_six_digits(self):
        self.assertEqual(len(str(users.reset_code())), 6)


if __name__ == "__main__":
    unittest.main()
