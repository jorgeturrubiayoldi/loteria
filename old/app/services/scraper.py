import requests
import re
import logging
from typing import List
from datetime import datetime
from app.models import Match

logger = logging.getLogger(__name__)

class ScraperService:
    def __init__(self):
        self.url = "https://www.resultados-futbol.com/quiniela"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

    def get_quiniela_matches(self) -> List[Match]:
        """
        Scrapes the current Quiniela matches from resultados-futbol.com
        """
        matches = []
        try:
            logger.info(f"Scraping Quiniela from {self.url}...")
            response = requests.get(self.url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            content = response.text
            
            # Extract matches using the verified regex
            # Pattern: <a href="/partido/team1/team2/id">
            # We look for links that start with /partido/ and have 3 segments
            
            # Note: The regex needs to be robust. 
            # Example: /partido/Rayo-Vallecano/Real-Oviedo/202622059
            
            # Using a set to avoid duplicates if links appear multiple times
            raw_links = set(re.findall(r'href="/partido/([^/"]+)/([^/"]+)/(\d+)"', content))
            
            logger.info(f"Found {len(raw_links)} unique match links.")
            
            for i, (home_slug, away_slug, match_id) in enumerate(raw_links):
                # Max 15 matches for Quiniela
                if i >= 15:
                    break
                    
                home_team = self._clean_name(home_slug)
                away_team = self._clean_name(away_slug)
                
                # Create a Match object
                # We don't have the date and time from the URL, so we set a placeholder 
                # or we could parse it from the HTML if we used BeautifulSoup (but regex is faster/simpler for now)
                # For the purpose of the game, "Upcoming" is usually enough if we just want the list.
                
                m = Match(
                    id=match_id,
                    home_team=home_team,
                    away_team=away_team,
                    date=datetime.now(), # Placeholder
                    round=0, 
                    status="SCHEDULED",
                    probability_home=0.33, # Default
                    probability_draw=0.33,
                    probability_away=0.33,
                    curious_fact="Match from official Quiniela"
                )
                matches.append(m)
                
        except Exception as e:
            logger.error(f"Error scraping Quiniela: {e}")
            # Fallback to empty list, caller should handle it
            
        return matches

    def _clean_name(self, slug: str) -> str:
        # Convert "rayo-vallecano" to "Rayo Vallecano"
        return slug.replace("-", " ").title()
