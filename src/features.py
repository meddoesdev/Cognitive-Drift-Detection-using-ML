import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

# Load combined data
df = pd.read_csv("data/app_usage.csv")

# Convert timestamp
df['timestamp'] = pd.to_datetime(df['timestamp'])

# Create 5-minute windows
df['window'] = df['timestamp'].dt.floor('5min')

features = []

# 🔥 STEP 1: Extract features ONLY (no labeling yet)
for (user, group, window), data in df.groupby(['user', 'group', 'window']):
    
    apps = data['app'].tolist()

    if len(apps) < 2:
        continue

    # ✅ REAL SWITCH COUNT
    switches = sum(1 for i in range(1, len(apps)) if apps[i] != apps[i-1])

    # Unique apps
    unique_apps = len(set(apps))

    # Entropy
    probs = pd.Series(apps).value_counts(normalize=True)
    entropy = -np.sum(probs * np.log2(probs))

    features.append({
        "user": user,
        "group": group,
        "window": window,
        "switches": switches,
        "unique_apps": unique_apps,
        "entropy": entropy
    })

# 🔥 STEP 2: Convert to DataFrame
feature_df = pd.DataFrame(features)

# 🚨 Safety check
if feature_df.empty:
    print("❌ No features generated. Check your data.")
    exit()

# 🔥 STEP 3: Compute thresholds (AFTER data exists)
switch_threshold = np.percentile(feature_df['switches'], 70)
entropy_threshold = np.percentile(feature_df['entropy'], 70)

print(f"Switch threshold: {switch_threshold}")
print(f"Entropy threshold: {entropy_threshold}")

# 🔥 STEP 4: Apply labeling
feature_df['label'] = feature_df.apply(
    lambda row: 1 if (row['switches'] > switch_threshold and row['entropy'] > entropy_threshold) else 0,
    axis=1
)

# Save
feature_df.to_csv("data/features.csv", index=False)

print("\n✅ Features generated per user.")
print("\nLabel distribution:")
print(feature_df['label'].value_counts())

print("\nSample:")
print(feature_df.head())