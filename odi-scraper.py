import requests
import hashlib
import time
from datetime import datetime


url = "https://belonging.umd.edu/"
interval = 60 * 5
hash_file = "hash.txt"

def get_page_hash(url):
    response = requests.get(url)
    response.raise_for_status()  # Ensure we got a valid response
    page_content = response.text.encode('utf-8')
    return hashlib.sha256(page_content).hexdigest()

def get_last_hash():
    try:
        with open(hash_file, "r") as f:
            return f.read().strip()
    except FileNotFoundError:
        return None
    
def save_hash(hash):
    with open(hash_file, "w") as f:
        f.write(hash)

while True:
    try:
        current_hash = get_page_hash(url)
        last_hash = get_last_hash()
        if last_hash and current_hash != last_hash:
            print(f"Change detected at {datetime.now()}")
        save_hash(current_hash)
    except Exception as e:
        print(f"Error occurred: {e}")   
    time.sleep(interval)