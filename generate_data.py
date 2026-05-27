import os
import random
from datetime import datetime, timedelta
import csv

# Create folder
os.makedirs("data/synthetic", exist_ok=True)

APPS = {
    "teen": ["Chrome", "Instagram", "YouTube", "Spotify", "WhatsApp"],
    "preadult": ["Chrome", "VSCode", "YouTube", "Notion", "WhatsApp"],
    "adult": ["Chrome", "VSCode", "Slack", "Excel", "Zoom"],
    "grandparent": ["Chrome", "YouTube", "Photos", "Mail"]
}

def generate_user_data(user_type, user_id):
    start_time = datetime(2026, 3, 22, 10, 0, 0)
    current_time = start_time
    
    rows = []
    
    # 30 minutes → every 2 seconds → ~900 rows
    for _ in range(900):
        
        # switching behavior varies by group
        if user_type == "teen":
            change_prob = 0.4
        elif user_type == "preadult":
            change_prob = 0.25
        elif user_type == "adult":
            change_prob = 0.15
        else:
            change_prob = 0.05
        
        if not rows or random.random() < change_prob:
            app = random.choice(APPS[user_type])
        else:
            app = rows[-1][1]  # keep same app
        
        rows.append([current_time.strftime("%Y-%m-%d %H:%M:%S"), app])
        current_time += timedelta(seconds=2)
    
    filename = f"data/synthetic/{user_type}_{user_id}.csv"
    
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "app"])
        writer.writerows(rows)

    print(f"Generated {filename}")

# Generate data
for group in ["teen", "preadult", "adult", "grandparent"]:
    for i in range(1, 16):  # 15 users each
        generate_user_data(group, i)