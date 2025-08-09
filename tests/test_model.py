# tests/test_model.py
import unittest
from model import RevenuePredictor
import pandas as pd

class TestModel(unittest.TestCase):
    def setUp(self):
        self.predictor = RevenuePredictor()
        self.df = pd.DataFrame({
            "date": ["2020-01-01"] * 10,
            "country": ["UK"] * 10,
            "quantity": [1]*10,
            "price": [10]*10,
            "revenue": [10]*10,
            "invoice_date": ["2020-01-01"]*10
        })

    def test_training(self):
        self.predictor.train(self.df)
        self.assertTrue(self.predictor.is_fitted)

    def test_prediction(self):
        self.predictor.train(self.df)
        pred = self.predictor.predict("UK", "2020-01-02")
        self.assertIsInstance(pred, float)

if __name__ == "__main__":
    unittest.main()