import pandas as pd
import glob
import os

# Get all synthetic files
files = glob.glob("data/synthetic/*.csv")

df_list = []

for file in files:
    temp = pd.read_csv(file)

    filename = os.path.basename(file)  # e.g. teen_1.csv
    
    # Extract user id
    temp["user"] = filename
    
    # Extract group (teen, preadult, adult, grandparent)
    temp["group"] = filename.split("_")[0]

    df_list.append(temp)

# Combine all data
combined_df = pd.concat(df_list, ignore_index=True)

# Save combined dataset
combined_df.to_csv("data/app_usage.csv", index=False)

print("✅ Combined dataset created!")
print("Total rows:", len(combined_df))
print("Total users:", len(files))
print("\nSample:")
print(combined_df.head())