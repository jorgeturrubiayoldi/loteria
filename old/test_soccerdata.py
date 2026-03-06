import soccerdata as sd
import pandas as pd
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_connection():
    try:
        logger.info("Connecting to FBref for La Liga...")
        # Initialize FBref scraper for the current season of La Liga
        # Using 2023-2024 (formatted as '2023/2024' usually work or '2324')
        # soccerdata often accepts 'ESP-La Liga'
        
        # Let's try FiveThirtyEight first as it's often faster/easier for simple match probs
        logger.info("Attempting to fetch data from FiveThirtyEight...")
        fte = sd.FiveThirtyEight(leagues="ESP-La Liga", seasons="2022/2023")
        games = fte.read_games()
        
        if not games.empty:
            logger.info("Successfully fetched games data from FiveThirtyEight!")
            print(games.head())
            return True
        else:
            logger.warning("Fetched data is empty.")
            return False

    except Exception as e:
        logger.error(f"Error connecting to soccerdata source: {e}")
        return False

if __name__ == "__main__":
    test_connection()
