# model.py
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
import joblib

class RevenuePredictor:
    def __init__(self):
        self.model = LinearRegression()
        self.encoder = LabelEncoder()
        self.is_fitted = False

    def prepare_features(self, df):
        df = df.copy()
        df["date"] = pd.to_datetime(df["date"])
        df["day_of_year"] = df["date"].dt.dayofyear
        df["year"] = df["date"].dt.year
        
        # ترميز الدولة
        df["country_encoded"] = self.encoder.fit_transform(df["country"])
        
        X = df[["day_of_year", "year", "country_encoded"]]
        y = df["revenue"]
        return X, y

    def train(self, df):
        X, y = self.prepare_features(df)
        self.model.fit(X, y)
        self.is_fitted = True

    def predict(self, country, date):
        if not self.is_fitted:
            raise Exception("Model not trained yet.")
        
        date = pd.to_datetime(date)
        day_of_year = date.dayofyear
        year = date.year
        country_encoded = self.encoder.transform([country])[0]
        
        X = [[day_of_year, year, country_encoded]]
        return self.model.predict(X)[0]

# للاختبار
if __name__ == "__main__":
    df = pd.read_csv("data/processed_data.csv")
    predictor = RevenuePredictor()
    predictor.train(df)
    pred = predictor.predict("United Kingdom", "2020-12-15")
    print(f"Prediction: {pred}")