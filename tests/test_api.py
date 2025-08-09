# tests/test_api.py
import unittest
import requests

BASE = "http://127.0.0.1:5000"

class TestAPI(unittest.TestCase):
    def test_predict(self):
        response = requests.get(f"{BASE}/predict", params={"country": "United Kingdom", "date": "2020-12-01"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("predicted_revenue", response.json())

    def test_predict_all(self):
        response = requests.get(f"{BASE}/predict_all")
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json(), list)

if __name__ == "__main__":
    unittest.main()