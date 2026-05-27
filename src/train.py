import pandas as pd
import os
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

os.makedirs("models", exist_ok=True)

# Load features
df = pd.read_csv("data/features.csv")

X = df[['switches', 'unique_apps', 'entropy']]
y = df['label']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Evaluate
preds = model.predict(X_test)

print("\nModel Evaluation:\n")
print(classification_report(y_test, preds))

# Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("\nModel saved to models/model.pkl")