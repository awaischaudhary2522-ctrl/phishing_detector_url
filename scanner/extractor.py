from urllib.parse import urlparse
import re
import string
import math


def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc
    prob = [domain.count(c)/len(domain) for c in set(domain)] if domain else []
    entropy = -sum(p * math.log2(p) for p in prob) if prob else 0

    features = {
        "url_length": len(url),
        "valid_url": 0 if parsed.netloc == '' else 1,
        "at_symbol": url.count("@"),
        "sensitive_words_count": sum(word in url for word in ["secure", "login", "verify", "account", "update", "banking"]),
        "path_length": len(parsed.path),
        "isHttps": 1 if parsed.scheme == "https" else 0,
        "nb_dots": url.count("."),
        "nb_hyphens": url.count('-'),
        "nb_and": url.count("&"),
        "nb_or": url.count("|"),
        "nb_www": url.count("www"),
        "nb_com": url.count(".com"),
        "nb_underscore": url.count("_"),
        "has_ip": 1 if re.findall(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', url) else 0,
        "num_subdomain": parsed.netloc.count("."),
        "domain_entropy": entropy,


    }

    return features

# if __name__ == "__main__":
#     url = "http://paypa1-secure-login.xyz/verify/account"
#     print(extract_features(url))
