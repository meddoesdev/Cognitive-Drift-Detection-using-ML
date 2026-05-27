import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/features.csv")

# Group-wise averages
grouped = df.groupby("group")[["switches", "entropy"]].mean()


# Load features dataset
import pandas as pd

df = pd.read_csv("data/features.csv")

print("\n=== DATASET STATS ===")

# Total samples
total_samples = len(df)
print("Total samples:", total_samples)

# Total users
total_users = df['user'].nunique()
print("Total users:", total_users)

# Samples per user (average)
samples_per_user = df.groupby('user').size().mean()
print("Average samples per user:", round(samples_per_user, 2))