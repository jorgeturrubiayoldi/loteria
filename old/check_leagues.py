import soccerdata as sd
import logging

# logging.basicConfig(level=logging.INFO)
print("Checking available leagues...")
# Create a dummy instance to access class listing if possible, or just try-catch
try:
    fbref = sd.FBref(leagues="ESP-Segunda División", seasons="2324")
    print("ESP-Segunda División WORKED")
except Exception as e:
    print(f"ESP-Segunda División Failed: {e}")

try:
    fbref = sd.FBref(leagues="ESP-La Liga 2", seasons="2324")
    print("ESP-La Liga 2 WORKED")
except Exception as e:
    print(f"ESP-La Liga 2 Failed: {e}")
