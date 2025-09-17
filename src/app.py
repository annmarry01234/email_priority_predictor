from flask import Flask, request, jsonify
from flask_cors import CORS   # ← add this
import pickle
import os

app = Flask(__name__)
CORS(app)   # ← add this line to allow frontend requests

# Load model + vectorizer
MODEL_PATH = os.path.join("models", "email_classifier.pkl")
VECTORIZER_PATH = os.path.join("models", "vectorizer.pkl")

with open(MODEL_PATH, "rb") as f:
    clf = pickle.load(f)
with open(VECTORIZER_PATH, "rb") as f:
    vectorizer = pickle.load(f)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "✅ Email Priority Classifier is running"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    subject = data.get("subject", "")
    body = data.get("body", "")
    text = subject + " " + body
    X_vec = vectorizer.transform([text])
    prediction = clf.predict(X_vec)[0]
    return jsonify({"prediction": prediction})

if __name__ == "__main__":
    app.run(debug=True)
