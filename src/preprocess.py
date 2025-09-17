import pandas as pd
import re
from sklearn.preprocessing import LabelEncoder

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)              # remove links
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)       # remove special chars
    return text

def load_dataset(path="data/emails.csv"):
    df = pd.read_csv(path)

    # Combine subject + body
    df["content"] = (df["subject"].fillna("") + " " + df["body"].fillna("")).apply(clean_text)

    # Encode labels
    le = LabelEncoder()
    df["label_encoded"] = le.fit_transform(df["label"])

    return df, le
if __name__ == "__main__":
    df, le = load_dataset("data/emails.csv")
    print(df.head())           # show first 5 rows
    print(df["label"].value_counts())  # show class distribution
