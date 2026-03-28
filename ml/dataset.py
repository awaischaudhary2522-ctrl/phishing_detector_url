import pandas as pd
from sklearn.model_selection import train_test_split
from scanner.extractor import extract_features

df = pd.read_csv("ml/malicious_phish.csv")


def fix_url(url):
    if not url.startswith('http'):
        return 'https://' + url
    return url


df['url'] = df['url'].apply(fix_url)


def safe_extract(url):
    try:
        return extract_features(url)
    except:
        return {key: 0 for key in ['url_length', 'valid_url', 'at_symbol',
                'sensitive_words_count', 'path_length', 'isHttps', 'nb_dots',
                                   'nb_hyphens', 'nb_and', 'nb_or', 'nb_www', 'nb_com',
                                   'nb_underscore', 'has_ip', 'num_subdomain', 'domain_entropy']}


X = pd.DataFrame(df['url'].apply(safe_extract).tolist())
y = df['type'].apply(lambda t: 0 if t == 'benign' else 1)


X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

print(X_train.shape, X_test.shape, y_train.shape, y_test.shape)
