import time
import csv
import os
from datetime import datetime
from AppKit import NSWorkspace
import subprocess

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

def get_active_app():
    script = 'tell application "System Events" to get name of first application process whose frontmost is true'
    return subprocess.check_output(["osascript", "-e", script]).decode().strip()

def normalize_app_name(app):
    mapping = {
        "Electron": "VSCode",
        "Code": "VSCode",
        "Google Chrome": "Chrome",
        "Safari": "Safari",
        "Finder": "Finder",
        "Spotify": "Spotify"
    }
    return mapping.get(app, app)

file_path = "data/app_usage.csv"
#file_path = "data/mock_app_usage.csv"

# If file doesn't exist, create and add header
file_exists = os.path.isfile(file_path)

with open(file_path, "a", newline="", buffering=1) as f:
    writer = csv.writer(f)

    if not file_exists:
        writer.writerow(["timestamp", "app"])

    last_app = None

    print("Tracking started... Press CTRL+C to stop.")

    try:
        while True:
            raw_app = get_active_app()
            app = normalize_app_name(raw_app)
            now = datetime.now()

            
            writer.writerow([now, app])
            f.flush()
            print(now, app)
                

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nTracking stopped.")