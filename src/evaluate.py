import pandas as pd
import joblib
from sklearn.metrics import classification_report, accuracy_score

# Load data
df = pd.read_csv("data/students.csv")

X = df.drop("passed", axis=1)
y = df["passed"]

# Load model
model = joblib.load("models/model.pkl")

# Predictions
preds = model.predict(X)

print("Accuracy:", accuracy_score(y, preds))
print("\nClassification Report:\n")
print(classification_report(y, preds))