import soccerdata as sd
import logging

logging.basicConfig(level=logging.INFO)

try:
    print("Initializing FBref for La Liga and La Liga 2...")
    fbref = sd.FBref(leagues=["ESP-La Liga", "ESP-La Liga 2"], seasons="2324")
    print("Initalization success.")
    
    print("Fetching schedule...")
    schedule = fbref.read_schedule()
    print(f"Fetched {len(schedule)} matches.")
    print(schedule.head())
    
except Exception as e:
    print(f"Failed: {e}")
