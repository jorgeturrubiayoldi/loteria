# import soccerdata as sd  <-- Removed top level import
import pandas as pd
from datetime import datetime
import logging
from typing import List, Optional
from app.models import Match, TeamStats
from app.services.scraper import ScraperService

logger = logging.getLogger(__name__)

class SoccerService:
    def __init__(self):
        # Initialize scraper for La Liga (Spain)
        # Switching to FBref as FiveThirtyEight is deprecated/removed in this version
        self.league = "ESP-La Liga"
        # Using '2324' as validated by debug script
        self.season = "2324" 
        try:
            print("Initializing FBref...")
            import soccerdata as sd
            self.sd = sd # Keep reference
            self.fbref = sd.FBref(leagues=self.league, seasons=self.season)
            # self.fbref = None
            print("FBref initialized successfully.")
        except BaseException as e:
            print(f"CRITICAL ERROR initializing FBref: {e}")
            logger.error(f"Failed to initialize soccerdata FBref: {e}")
            self.fbref = None

    def get_current_matches(self) -> List[Match]:
        """
        Fetches the current week's matches.
        Prioritizes the scraped Quiniela list.
        """
        matches = []
        scraper = ScraperService()
        
        # 1. Try Scraping Data (Real Quiniela List)
        try:
            scraped_matches = scraper.get_quiniela_matches()
            if scraped_matches and len(scraped_matches) > 0:
                logger.info(f"Using {len(scraped_matches)} matches from Scraper.")
                
                # TODO: Enrich with stats from self.fbref if available
                # For now, just return the scraped list which has the correct teams
                return scraped_matches
            else:
                logger.warning("Scraper returned no matches. Falling back to FBref/Mock.")
        except Exception as e:
            logger.error(f"Scraper failed: {e}")
            
        # 2. Fallback to FBref (Old Logic)
        try:
            if self.fbref:
                logger.info("Fetching schedule from FBref...")
                games = self.fbref.read_schedule()
                # ... (rest of the logic same as before, abbreviated here)
                upcoming = games[games['date'] >= datetime.now()]
                
                if upcoming.empty:
                    upcoming = games.sort_values('date', ascending=False).head(10)

                for idx, row in upcoming.iterrows():
                    m = Match(
                        id=str(idx),
                        home_team=row['home_team'],
                        away_team=row['away_team'],
                        date=row['date'],
                        round=0,
                        status="SCHEDULED",
                        probability_home=0.40,
                        probability_draw=0.30,
                        probability_away=0.30,
                        curious_fact="Data from FBref (Fallback)"
                    )
                    matches.append(m)

        except Exception as e:
            logger.error(f"Error fetching matches from FBref: {e}")
        
        if not matches:
             matches = self.mock_matches()
        
        return matches

    def mock_matches(self) -> List[Match]:
        logger.info("Generating mock matches.")
        return [
            Match(id="1", home_team="Real Madrid", away_team="Barcelona", date=datetime.now(), round=25, status="SCHEDULED", probability_home=0.45, probability_draw=0.25, probability_away=0.30, curious_fact="El Clásico always brings surprises."),
            Match(id="2", home_team="Atletico Madrid", away_team="Sevilla", date=datetime.now(), round=25, status="SCHEDULED", probability_home=0.55, probability_draw=0.25, probability_away=0.20),
            Match(id="3", home_team="Valencia", away_team="Villarreal", date=datetime.now(), round=25, status="SCHEDULED", probability_home=0.35, probability_draw=0.30, probability_away=0.35),
            Match(id="4", home_team="Real Sociedad", away_team="Athletic Club", date=datetime.now(), round=25, status="SCHEDULED", probability_home=0.40, probability_draw=0.30, probability_away=0.30),
            Match(id="5", home_team="Betis", away_team="Celta Vigo", date=datetime.now(), round=25, status="SCHEDULED", probability_home=0.50, probability_draw=0.25, probability_away=0.25),
        ]

    def get_team_stats(self, team_name: str) -> Optional[TeamStats]:
        """
        Fetches rudimentary team stats.
        Note: FiveThirtyEight provides SPI (Soccer Power Index) but not detailed table stats directly in read_games.
        We might need another source like FBref for detailed table, but sticking to 538 for simplicity first.
        """
        # Placeholder for implementation using a standings source
        return None
