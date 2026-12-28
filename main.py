from flask import Flask, render_template, request, render_template_string
import pandas as pd
import joblib
import re
import os
from urllib.parse import urlparse

app = Flask(__name__)

# Load improved model
model_path = os.path.join(
    os.path.dirname(__file__),
    "url_phishing_model_v2.pkl"
)

url_model = joblib.load(model_path)

url_features = list(url_model.feature_names_in__)


# Extract URL features
def extract_url_features(url):

    parsed = urlparse(url)
    domain = parsed.netloc.replace("www.", "")
    clean_url = url.replace("https://", "").replace("http://", "")

    letters = sum(c.isalpha() for c in clean_url)
    digits = sum(c.isdigit() for c in clean_url)
    special = sum(not c.isalnum() for c in clean_url)

    features = {
        'URLLength': len(clean_url),
        'DomainLength': len(domain),
        'IsDomainIP': int(bool(re.match(r'^\d+\.\d+\.\d+\.\d+$', domain))),
        'NoOfSubDomain': max(0, len(domain.split('.')) - 2),
        'HasObfuscation': int('@' in url),
        'NoOfObfuscatedChar': url.count('@'),
        'ObfuscationRatio': url.count('@') / max(len(url), 1),
        'NoOfLettersInURL': letters,
        'LetterRatioInURL': letters / max(len(clean_url), 1),
        'NoOfDegitsInURL': digits,
        'DegitRatioInURL': digits / max(len(clean_url), 1),
        'NoOfEqualsInURL': url.count('='),
        'NoOfQMarkInURL': url.count('?'),
        'NoOfAmpersandInURL': url.count('&'),
        'NoOfOtherSpecialCharsInURL': special,
        'SpacialCharRatioInURL': special / max(len(clean_url), 1),
        'IsHTTPS': int(parsed.scheme == 'https')
    }

    return features


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    url = request.form.get("url", "").strip()

    if not url:
        return "Please enter a website URL."

    try:
        if not urlparse(url).scheme:
            url = "https://" + url

        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            return "Please enter a valid URL."

        features = extract_url_features(url)

        input_data = pd.DataFrame(
            [features],
            columns=url_features
        )

        prediction = int(url_model.predict(input_data)[0])

        probabilities = url_model.predict_proba(input_data)[0]

        classes = list(url_model.classes_)

        p0 = float(probabilities[classes.index(0)])
        p1 = float(probabilities[classes.index(1)])

        label = "PHISHING" if prediction == 0 else "LEGITIMATE"

        return render_template_string("""
            <h2>AI Phishing URL Detection Result</h2>

            <p>Website URL: {{ url }}</p>
            <p>Predicted Label: {{ label }}</p>
            <p>Class 0 Probability: {{ p0 }}</p>
            <p>Class 1 Probability: {{ p1 }}</p>

            <a href="/">Check Another URL</a>
        """, url=url, label=label, p0=p0, p1=p1)

    except Exception as e:
        return f"Prediction Error: {e}"


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
