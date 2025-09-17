import pandas as pd
import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report

# Path to your dataset
DATA_PATH = os.path.join("data", "emails.csv")

def train():
    # Load dataset
    df = pd.read_csv(DATA_PATH)

    # Use both subject + body as the text input
    df["text"] = df["subject"].astype(str) + " " + df["body"].astype(str)

    # Features & labels
    X = df["text"]
    y = df["label"]

    # Convert text → TF-IDF features
    vectorizer = TfidfVectorizer(stop_words="english")
    X_vec = vectorizer.fit_transform(X)

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X_vec, y, test_size=0.2, random_state=42
    )

    # Train Naive Bayes model
    clf = MultinomialNB()
    clf.fit(X_train, y_train)

    # Evaluate
    y_pred = clf.predict(X_test)
    print("📊 Classification Report:\n", classification_report(y_test, y_pred))

    # Save model + vectorizer
    os.makedirs("models", exist_ok=True)
    with open("models/email_classifier.pkl", "wb") as f:
        pickle.dump(clf, f)
    with open("models/vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)

    print("✅ Model and vectorizer saved in models/")

if __name__ == "__main__":
    train()
