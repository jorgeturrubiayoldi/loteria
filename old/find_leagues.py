import soccerdata as sd
import logging

try:
    print("Listing leagues...")
    # This usually throws an error if we pass a bad league, and prints valid ones in the error message
    # or we can inspect the source code if we could.
    # But actually, sd.FBref.available_leagues() might exist?
    # Let's try to just print the error which contains the list.
    fbref = sd.FBref(leagues="INVALID_LEAGUE", seasons="2324")
except Exception as e:
    msg = str(e)
    if "Invalid league" in msg or "valid leagues are" in msg:
        print("FOUND LEAGUES LIST IN ERROR:")
        # Print only lines containing ESP
        input_list = msg.split("'")
        esp_leagues = [l for l in input_list if "ESP" in l]
        print(esp_leagues)
    else:
        print(f"Error didn't contain league list: {e}")
