from django.shortcuts import render
from scanner.extractor import extract_features
import torch
import joblib
import pandas as pd
from pymongo import MongoClient
from datetime import datetime


model = torch.load("model.pth", weights_only=False)
scaler = joblib.load("ml/scaler.pkl")
rf_model = joblib.load("ml/rf_model.pkl")

client = MongoClient('mongodb://localhost:27017/')
db = client['phishing_detector']
scans_collection = db['scans']


def home(request):
    return render(request, "scanner/index.html")


def scan(request):
    if request.method == "POST":
        url = request.POST.get("url")

        features = extract_features(url)
        scan_df = pd.DataFrame([features])
        scan_scaled = scaler.transform(scan_df)
        scan_t = torch.tensor(scan_scaled, dtype=torch.float32)

        pytorch_score = torch.sigmoid(model(scan_t)).item()
        rf_score = rf_model.predict_proba(scan_df)[0][1]
        final_score = (pytorch_score + rf_score) / 2

        if final_score < 0.2:
            verdict = "Safe"
            color = "green"
        elif final_score < 0.4:
            verdict = "Probably Safe"
            color = "lightgreen"
        elif final_score < 0.6:
            verdict = "Suspicious"
            color = "orange"
        else:
            verdict = "Phishing / Malicious"
            color = "red"

        context = {
            "url": url,
            "score": round(final_score * 100, 2),
            "verdict": verdict,
            "color": color,
        }

        socre = {
            "url": url,
            "score": final_score,
            "verdict": verdict,
            "timestamp": datetime.now()

        }
        scans_collection.insert_one(socre)

        return render(request, "scanner/result.html", context)

    return render(request, "scanner/index.html")


def history(request):
    scans = list(scans_collection.find().sort("timestamp", -1))
    context = {"scans": scans}
    return render(request, "scanner/history.html", context)