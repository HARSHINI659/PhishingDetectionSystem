# updated_manual_extractor.py
import urllib.parse
import numpy as np

EXPECTED_MANUAL = 23  # number of manual features

def normalize_url(url):
    """
    Ensure URL has a scheme. If missing, add http://
    """
    try:
        parsed = urllib.parse.urlparse(url)
        if not parsed.scheme:
            url = "http://" + url
            parsed = urllib.parse.urlparse(url)
        return parsed
    except:
        # fallback: empty parse
        return urllib.parse.urlparse("http://example.com")

def extract_features(urls):
    """
    Extract manual features from a list or pandas Series of URLs.
    Always returns a fixed-length feature vector.
    """
    all_features = []

    for url in urls:
        try:
            parsed = normalize_url(str(url))
            hostname = parsed.hostname or ""
            path = parsed.path or ""
            scheme = parsed.scheme or ""

            # --- Manual numeric features ---
            features = [
                len(url),                            # total length
                url.count('.'),                      # number of dots
                url.count('-'),                      # number of dashes
                url.count('@'),                      # number of '@'
                1 if scheme.lower() == "https" else 0,  # HTTPS presence
                len(hostname),                       # domain length
                len(path),                           # path length
                url.count('?'),                      # query indicator
                url.count('='),                      # parameters
                url.count('%'),                      # encoded chars
                url.count(':'),                      # colons
                url.count('_'),                      # underscores
                1 if '//' in url else 0,             # double slashes
                1 if 'login' in url.lower() else 0,
                1 if 'bank' in url.lower() else 0,
                1 if 'secure' in url.lower() else 0,
                1 if 'update' in url.lower() else 0,
                1 if 'free' in url.lower() else 0,
                1 if 'verify' in url.lower() else 0,
                1 if len(url) > 75 else 0,
                1 if len(url) > 100 else 0,
                1 if len(url) > 150 else 0,
                1 if len(url) > 200 else 0,
            ]
        except:
            # If any unexpected error, return zero vector
            features = [0] * EXPECTED_MANUAL

        all_features.append(features)

    return np.array(all_features)
