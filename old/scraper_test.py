import requests
from bs4 import BeautifulSoup

url = "https://www.resultados-futbol.com/quiniela"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    print(f"Fetching {url}...")
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Based on the previous read_url_content, looks like standard links or a list
    # Let's inspect the structure by finding the rows. 
    # Usually Quiniela rows are in a table or list.
    
    # Looking for the specific match rows. 
    # In common scraping for this site, matches might be in tr or div with specific classes.
    # Let's try to find all text that looks like "Team - Team" first to see raw data
    
    print("Extracting matches...")
    
    # Strategy 1: Look for the 'box_quiniela' or table
    # I'll rely on generic parsing first to see what we get.
    
    questions = soup.find_all("tr") # Quiniela is usually a table
    
    matches = []
    for row in questions:
        # Check if it has 1X2 checkboxes or similar generic structure
        cells = row.find_all("td")
        if len(cells) > 2:
            # Usually Home - Away is text in one of the cells
            text = row.get_text(" ", strip=True)
            matches.append(text)
            
    print(f"Found {len(questions)} rows.")
    for i, row in enumerate(questions[:5]):
        print(f"--- ROW {i+1} ---")
        print(row.prettify())


except Exception as e:
    print(f"Error: {e}")
