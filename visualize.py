# visualize.py
import pandas as pd
import matplotlib.pyplot as plt
from model import RevenuePredictor
import numpy as np

def eda_plots(df):
    df["date"] = pd.to_datetime(df["date"])
    daily = df.groupby("date")["revenue"].sum()

    plt.figure(figsize=(12, 6))
    daily.plot(title="Daily Revenue Over Time")
    plt.ylabel("Revenue")
    plt.xlabel("Date")
    plt.savefig("plots/revenue_trend.png")
    plt.close()

    country_rev = df.groupby("country")["revenue"].sum().sort_values(ascending=False)
    country_rev.plot(kind="bar", title="Revenue by Country")
    plt.ylabel("Total Revenue")
    plt.tight_layout()
    plt.savefig("plots/revenue_by_country.png")
    plt.close()

def compare_with_baseline(df, predictor):
    # نموذج أساسي: متوسط الإيرادات
    baseline = df["revenue"].mean()
    test_date = "2020-12-01"
    pred_uk = predictor.predict("United Kingdom", test_date)
    
    plt.figure(figsize=(6, 4))
    plt.bar(["Baseline", "Our Model"], [baseline, pred_uk])
    plt.title("Model vs Baseline (UK, Dec 1)")
    plt.ylabel("Predicted Revenue")
    plt.savefig("plots/model_comparison.png")
    plt.close()

if __name__ == "__main__":
    df = pd.read_csv("data/processed_data.csv")
    os.makedirs("plots", exist_ok=True)
    eda_plots(df)
    
    predictor = RevenuePredictor()
    predictor.train(df)
    compare_with_baseline(df, predictor)