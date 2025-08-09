# app.py
from flask import Flask, request, jsonify
import logging
from datetime import datetime
import os
from model import RevenuePredictor

app = Flask(__name__)

# تحميل النموذج
predictor = RevenuePredictor()
df = pd.read_csv("data/processed_data.csv")
predictor.train(df)

# إعداد التسجيل
logging.basicConfig(filename=f"logs/app_{datetime.now().date()}.log",
                    level=logging.INFO,
                    format='%(asctime)s - %(message)s')

@app.route("/predict", methods=["GET"])
def predict():
    country = request.args.get("country")
    date = request.args.get("date")
    
    if not country or not date:
        return jsonify({"error": "Please provide country and date"}), 400

    try:
        prediction = predictor.predict(country, date)
        result = {"country": country, "date": date, "predicted_revenue": prediction}
        
        # تسجيل الطلب
        logging.info(f"Prediction: {result}")
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/predict_all", methods=["GET"])
def predict_all():
    countries = ["United Kingdom", "Germany", "USA", "EIRE", "Singapore"]
    date = request.args.get("date", "2020-12-01")
    results = []
    for country in countries:
        try:
            pred = predictor.predict(country, date)
            results.append({"country": country, "predicted_revenue": pred})
        except:
            continue
    return jsonify(results)

if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)
    app.run(host="0.0.0.0", port=5000)