# ingest_data.py
import pandas as pd
import os
from datetime import datetime

def load_data(data_dir="data"):
    files = [f for f in os.listdir(data_dir) if f.endswith(".json")]
    dataframes = []
    for file in files:
        df = pd.read_json(os.path.join(data_dir, file))
        dataframes.append(df)
    df = pd.concat(dataframes, ignore_index=True)
    
    # تنظيف بسيط
    df.dropna(subset=["customer_id", "price"], inplace=True)
    df["revenue"] = df["quantity"] * df["price"]
    df["date"] = pd.to_datetime(df["invoice_date"]).dt.date
    
    return df

if __name__ == "__main__":
    df = load_data()
    print(f"Loaded {len(df)} records.")
    df.to_csv("data/processed_data.csv", index=False)