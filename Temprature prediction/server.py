from flask import Flask, request
import csv
import os
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "data.csv"

# Create CSV if not exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "temperature"])

@app.route("/send", methods=["POST"])
def receive_temperature():
    data = request.json
    temperature = data.get("temperature")

    if temperature is None:
        return {"status": "error", "message": "No temperature received"}

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Append to CSV
    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, temperature])

    print(f"[OK] {timestamp} → Temp: {temperature}°C")

    return {"status": "success", "message": "Data saved"}

if __name__ == "__main__":
    print("\n====================================")
    print("  SERVER RUNNING ON LOCAL NETWORK")
    print("====================================")
    print("Open ESP32 URL as: http://YOUR_PC_IP:5000/send")
    print("Example: http://192.168.1.5:5000/send\n")
    
    app.run(host="0.0.0.0", port=5000)
