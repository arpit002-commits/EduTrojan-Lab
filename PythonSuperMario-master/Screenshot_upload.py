# educational_screenshot_sender.py
import pyautogui
import requests
import time
from datetime import datetime

SERVER_URL = "SERVER_URL = "http://localhost:3000/upload"

def capture_and_send():
    screenshot = pyautogui.screenshot()
    filename = f"capture-{datetime.utcnow().isoformat()}.png"
    screenshot.save(filename)

    with open(filename, "rb") as f:
        res = requests.post(SERVER_URL, files={"file": f})
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {res.text}")

while True:
    capture_and_send()
    time.sleep(30)   # capture every 30 seconds
