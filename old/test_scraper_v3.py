import requests
import re

url = "https://www.resultados-futbol.com/quiniela"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    print(f"Fetching {url}")
    response = requests.get(url, headers=headers)
    
    # Regex to find match links
    # Pattern: <a href="/partido/team1/team2/id">
    
    # Look for the specific table or box first to avoid past/future matches if possible
    # But usually the main quiniela page just lists the current one.
    
    content = response.text
    
    # Simple regex for the href
    # unique links
    links = set(re.findall(r'href="/partido/([^/"]+)/([^/"]+)/(\d+)"', content))
    
    print(f"Found {len(links)} unique match links.")
    
    matches = []
    
    for l in links:
        home, away, id = l
        # Clean up names (replace - with space, title case)
        home = home.replace("-", " ").title()
        away = away.replace("-", " ").title()
        matches.append(f"{home} vs {away}")
        
    # If the regex is too strict, let's just print the hrefs found
    if not matches:
        print("Strict regex failed. Printing all /partido/ links...")
        all_partido = re.findall(r'href="/partido/([^"]+)"', content)
        for l in all_partido[:20]:
            print(l)
            
    # Print matches
    for m in matches:
        print(m)

except Exception as e:
    print(f"Error: {e}")
