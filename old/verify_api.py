import requests
import time
import sys

def verify_api():
    url = "http://127.0.0.1:8000/api/matches"
    try:
        print(f"Connecting to {url}...")
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print("Successfully connected to API!")
            matches = response.json()
            print(f"Received {len(matches)} matches.")
            if matches:
                print("Sample match:", matches[0])
            return True
        else:
            print(f"Failed with status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"Connection failed: {e}")
        return False

if __name__ == "__main__":
    # Wait for server to start
    time.sleep(5)
    if verify_api():
        sys.exit(0)
    else:
        sys.exit(1)
