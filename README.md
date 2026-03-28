# Phishing URL Detector

A machine learning-powered web application that detects phishing, malware, and malicious URLs using an ensemble of a PyTorch neural network and a Random Forest classifier.

## Demo

Paste any URL → get an instant threat score with confidence percentage and verdict.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Web Framework | Django |
| ML Models | PyTorch (Neural Network) + Scikit-learn (Random Forest) |
| Feature Engineering | Custom Python extractor (16 features) |
| Data Processing | Pandas, NumPy |
| Database | MongoDB (scan history) |
| Visualization | Chart.js |
| Language | Python 3 |

## How It Works

1. User pastes a URL into the web interface
2. 16 features are extracted from the URL (entropy, IP detection, suspicious keywords, subdomain depth, etc.)
3. Features are passed through two models:
   - **PyTorch Neural Network** (3 layers: 16 → 24 → 8 → 1)
   - **Random Forest** (100 decision trees)
4. Scores are averaged (ensemble method) to produce a final threat score
5. Result is displayed with verdict and saved to MongoDB

## ML Pipeline

```
URL Input
    ↓
Feature Extraction (extractor.py)
    ↓
StandardScaler Normalization
    ↓
PyTorch Model → score 1
Random Forest  → score 2
    ↓
Ensemble Average → Final Score (0–1)
    ↓
Verdict: Safe / Suspicious / Phishing
```

## Features Extracted

| Feature | Description |
|---------|-------------|
| `url_length` | Total length of the URL |
| `valid_url` | Whether the URL has a valid domain |
| `isHttps` | HTTPS vs HTTP |
| `nb_dots` | Number of dots |
| `nb_hyphens` | Number of hyphens |
| `nb_www` | Contains www |
| `nb_com` | Contains .com |
| `at_symbol` | Contains @ symbol |
| `nb_and` | Number of & characters |
| `nb_or` | Number of pipe characters |
| `nb_underscore` | Number of underscores |
| `sensitive_words_count` | Count of words like login, verify, account |
| `path_length` | Length of URL path |
| `has_ip` | Contains IP address instead of domain |
| `num_subdomain` | Number of subdomains |
| `domain_entropy` | Shannon entropy of domain (randomness) |

## Dataset

Trained on **651,191 labeled URLs** from the [Malicious URLs Dataset](https://www.kaggle.com/datasets/sid321axn/malicious-urls-dataset):
- 428,103 benign
- 96,457 defacement
- 94,111 phishing
- 32,520 malware

## Project Structure

```
phishing_detector/
├── ml/
│   ├── dataset.py        # Data loading and preprocessing
│   ├── model.py          # PyTorch neural network architecture
│   ├── train.py          # PyTorch training script
│   ├── train_rf.py       # Random Forest training script
│   └── predictor.py      # CLI predictor (standalone)
├── scanner/
│   ├── extractor.py      # URL feature extraction
│   ├── views.py          # Django views
│   ├── url.py            # URL routing
│   └── templates/
│       └── scanner/
│           ├── index.html    # Homepage with URL form
│           ├── result.html   # Scan result page
│           └── history.html  # Scan history page
├── phishing_detector/
│   ├── settings.py
│   └── urls.py
└── manage.py
```

## Setup & Installation

```bash
# Clone the repo
git clone https://github.com/awaischaudhary2522-ctrl/phishing_detector_url.git
cd phishing_detector_url

# Install dependencies
pip install django torch scikit-learn pandas numpy pymongo joblib

# Download dataset from Kaggle and place in ml/
# https://www.kaggle.com/datasets/sid321axn/malicious-urls-dataset

# Train the models
python3 -m ml.train
python3 -m ml.train_rf

# Start MongoDB
sudo systemctl start mongod

# Run the server
python3 manage.py runserver
```

Then visit `http://localhost:8000`

## Pages

- `/` — URL scanner homepage
- `/scan/` — POST endpoint that runs prediction
- `/history/` — View all past scans from MongoDB

## Author

**Muhammad Awais Chaudhry**
- GitHub: [@awaischaudhary2522-ctrl](https://github.com/awaischaudhary2522-ctrl)
- Email: awaischaudhary2522@gmail.com
