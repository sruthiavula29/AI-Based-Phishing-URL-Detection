# 🔐 AI-Based Phishing URL Detection System

## About the Project
The AI-Based Phishing URL Detection System is a machine learning cybersecurity project that analyses website URLs and predicts whether they are potentially phishing or legitimate.

## Objectives
- Detect potentially suspicious URLs.
- Apply Machine Learning in cybersecurity.
- Extract URL-based features.
- Build a user-friendly web application.
- Improve phishing detection using a Random Forest classifier.

## Technologies Used
- Python
- Machine Learning
- Random Forest Classifier
- Pandas
- NumPy
- Scikit-learn
- Flask
- HTML
- CSS
- Google Colab
- Ngrok

## Dataset
- Dataset: PhiUSIIL Phishing URL Dataset
- Total Records: 235,795
- Original Dataset Columns: 56
- Selected URL Features: 17
- Label 0: Phishing
- Label 1: Legitimate

## Model Performance

Algorithm: Random Forest Classifier

Test Dataset Accuracy: 99.58%

Confusion Matrix:
- Correct phishing predictions: 20,026
- Correct legitimate predictions: 26,937
- Incorrect phishing predictions: 163
- Incorrect legitimate predictions: 33

The accuracy is measured on a held-out portion of the dataset.

## How It Works
1. The user enters a website URL.
2. The system extracts URL-based features.
3. The features are passed to the trained ML model.
4. The model predicts whether the URL is potentially phishing or legitimate.
5. The result is displayed on the website.

## Project Features
- URL feature extraction
- Machine learning classification
- Flask API integration
- User-friendly web interface
- Phishing and legitimate probability display

## Testing
The improved model was tested using several URLs, including:
- Google
- Wikipedia
- Southbank Mosaics
- Uni-Mainz
- A suspicious-looking login URL

## Project Limitations
- The model may incorrectly classify some URLs.
- Dataset accuracy does not guarantee real-world performance.
- URL-based analysis alone cannot establish whether a website is safe.
- The system is experimental and should not be used as the only security check.

## Future Improvements
- Improve feature extraction.
- Test using independent datasets.
- Improve real-world detection performance.
- Develop a browser extension.
- Add website reputation checking.

## Improved Machine Learning Model
Algorithm: Random Forest Classifier
Model File: url_phishing_model_v2.pkl
Dataset: PhiUSIIL Phishing URL Dataset
Selected Features: 17
Test Accuracy: 99.58%

## Confusion Matrix Results
Correct predictions: 46,963
Incorrect predictions: 196
Total test samples: 47,159
The improved model was tested with legitimate and suspicious-looking URLs.

## Project Information
- Project Type: Personal Self Project
- Domain: AI & ML / Cybersecurity
- Algorithm: Random Forest Classifier
- Model: Improved Random Forest Model

## How to Run the Project Locally

### Requirements
- Python 3
- pip

### Installation

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Install the required libraries:
```bash
pip install -r requirements.txt
```
4. Make sure `url_phishing_model_v2.pkl` is present in the same folder as `main.py`.

## Run the Application
```bash
python main.py
```
5. Open your browser and visit:
http://127.0.0.1:5000
6. Enter a website URL and click Check URL.
