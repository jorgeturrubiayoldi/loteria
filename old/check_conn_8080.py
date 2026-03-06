import requests
try:
    print("Checking API on 8080...")
    r = requests.get("http://127.0.0.1:8080/api/matches")
    print(f"Status: {r.status_code}")
    print(f"Data: {r.text[:100]}...")
except Exception as e:
    print(f"Failed: {e}")
