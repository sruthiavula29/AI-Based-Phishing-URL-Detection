from flask import Flask, render_template, request, render_template_string
import requests

app = Flask(__name__)

# Google Colab ML API URL
API_URL = "https://robe-uncrown-laptop.ngrok-free.dev/ml-predict"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    url = request.form.get("url", "")

    try:
        response = requests.post(
            API_URL,
            json={"url": url},
            headers={"ngrok-skip-browser-warning": "true"},
            timeout=30
        )

        response.raise_for_status()
        result = response.json()

        return render_template_string("""
            <h2>AI Phishing URL Detection Result</h2>
            <p>Website URL: {{ url }}</p>
            <p>Predicted Label: {{ label }}</p>
            <p>Class 0 Probability: {{ p0 }}</p>
            <p>Class 1 Probability: {{ p1 }}</p>
            <a href="/">Check Another URL</a>
        """,
        url=url,
        label=(
              "PHISHING" if result["predicted_label"] == 0
    else "LEGITIMATE"
        ),
        p0=result["class_0_probability"],
        p1=result["class_1_probability"])

    except Exception as e:
        return f"API Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)