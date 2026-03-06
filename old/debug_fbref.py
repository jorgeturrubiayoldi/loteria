import soccerdata as sd
import logging

logging.basicConfig(level=logging.INFO)

try:
    print("Attempting to init FBref with '2023-2024'...")
    sd.FBref(leagues="ESP-La Liga", seasons="2023-2024")
    print("Success with '2023-2024'")
except Exception as e:
    print(f"Failed '2023-2024': {e}")

try:
    print("Attempting to init FBref with '2324'...")
    sd.FBref(leagues="ESP-La Liga", seasons="2324")
    print("Success with '2324'")
except Exception as e:
    print(f"Failed '2324': {e}")
