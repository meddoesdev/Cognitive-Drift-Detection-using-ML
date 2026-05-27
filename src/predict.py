import pickle
import pandas as pd

# Load model
with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

# Load features
df = pd.read_csv("data/features.csv")

# 🔥 GROUP BY USER → predict for each user
latest_per_user = df.sort_values("window").groupby("user").tail(1)

X = latest_per_user[['switches', 'unique_apps', 'entropy']]

predictions = model.predict(X)
proba = model.predict_proba(X)

latest_per_user['prediction'] = predictions
latest_per_user['confidence'] = proba.max(axis=1)

# Pretty print
for _, row in latest_per_user.iterrows():
    print(f"User: {row['user']} ({row['group']})")
    print("Prediction:", "Distracted" if row['prediction'] == 1 else "Focused")
    print("Confidence:", round(row['confidence'], 2))
    print("-" * 40)