import requests
import json

try:
    print("Checking API on 8080...")
    r = requests.get("http://127.0.0.1:8080/api/matches")
    print(f"Status: {r.status_code}")
    data = r.json()
    print(f"Found {len(data)} matches.")
    for m in data[:5]:
        print(f"{m['home_team']} vs {m['away_team']}")
except Exception as e:
    print(f"Failed: {e}")
