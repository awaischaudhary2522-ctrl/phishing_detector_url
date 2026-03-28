from scanner.extractor import extract_features
import torch
import torch.nn as nn
import joblib
import pandas as pd


url = input("Enter a URL that you want to Test that's Phishing or safe: ")
scan = extract_features(url)

scaler = joblib.load("ml/scaler.pkl")
scan_df = pd.DataFrame([scan])
scan_scaled = scaler.transform(scan_df)
scan_t = torch.tensor(scan_scaled, dtype=torch.float32)

pytorch_model = torch.load("model.pth", weights_only=False)
pytorch_score = torch.sigmoid(pytorch_model(scan_t)).item()

rf_model = joblib.load("ml/rf_model.pkl")
rf_score = rf_model.predict_proba(scan_df)[0][1]

final_score = (pytorch_score + rf_score) / 2
print(f"Your url score is {final_score}")

if final_score < 0.2:
    print(f"Its completely Safe with a score of {final_score:.2f}")
elif final_score < 0.4:
    print(f"Its Safe with a score of {final_score:.2f}")
elif final_score < 0.6:
    print(f"Its Suspicious — proceed with caution. Score: {final_score:.2f}")
else:
    print(f"Its Phishing/Malicious with a score of {final_score:.2f}")
