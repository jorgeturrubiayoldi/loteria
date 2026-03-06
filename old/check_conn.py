import requests
try:
    print("Checking API...")
    r = requests.get("http://127.0.0.1:8000/")
    print(f"Status: {r.status_code}")
except Exception as e:
    print(f"Failed: {e}")
