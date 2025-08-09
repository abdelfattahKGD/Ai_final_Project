# tests/test_logging.py
import unittest
import os
from datetime import datetime

class TestLogging(unittest.TestCase):
    def test_log_file_exists(self):
        log_file = f"logs/app_{datetime.now().date()}.log"
        self.assertTrue(os.path.exists(log_file))

    def test_log_content(self):
        log_file = f"logs/app_{datetime.now().date()}.log"
        with open(log_file, "r") as f:
            content = f.read()
            self.assertIn("Prediction", content)

if __name__ == "__main__":
    unittest.main()