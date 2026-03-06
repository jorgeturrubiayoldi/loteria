import requests
from bs4 import BeautifulSoup

url = "https://www.resultados-futbol.com/quiniela"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    print(f"Fetching {url}")
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Attempt 1: Finding the specific quiniela table
    # Usually it's in a box
    
    matches = []
    
    # Let's try to find rows with class 'vevent' or inside 'box_quiniela'
    # RF uses .item usually for lists of matches
    
    rows = soup.select("tr")
    print(f"Scanning {len(rows)} rows for matches...")
    
    count = 0
    for row in rows:
        # Search for team names. 
        # structure often: td.equipo1 > a, td.equipo2 > a
        
        team1_cell = row.select_one("td.equipo1, team-home, .local")
        team2_cell = row.select_one("td.equipo2, team-away, .visitor")
        
        t1 = ""
        t2 = ""
        
        if team1_cell:
            t1 = team1_cell.get_text(strip=True)
        if team2_cell:
            t2 = team2_cell.get_text(strip=True)
            
        if t1 and t2:
             print(f"Found Match: {t1} - {t2}")
             count += 1
             
        if count >= 15:
            break
            
    if count == 0:
        print("No matches found with standard selectors. Printing first 3 rows text:")
        for r in rows[:3]:
            print(r.get_text(strip=True))
            
except Exception as e:
    print(f"Error: {e}")
