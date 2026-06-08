import requests
import sys
import subprocess
import time

def auto_install():
    subprocess.check_call([sys.executable, "-m", "pip", "install", "bs4", "requests"])

auto_install()

from bs4 import BeautifulSoup

CHANNEL = "ConfigsHUB2" # Or any other desired channel(یا یک کانال دیگری)
last_messages = set()

while True:
    try:
        url = f"https://t.me/s/{CHANNEL}"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        
        messages = soup.find_all("div", class_="tgme_widget_message_text")
        
        current_messages = []
        for msg in messages:
            text = msg.get_text(strip=True)
            if text:
                current_messages.append(text)
      
        new_messages = []
        for msg in current_messages:
            if msg not in last_messages:
                new_messages.append(msg)
        
        for msg in new_messages:
            print(msg)
        
        last_messages = set(current_messages)
        
        time.sleep(5)
      
    except KeyboardInterrupt:
        break
    except Exception as e:
        time.sleep(5)
