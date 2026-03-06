import requests
from bs4 import BeautifulSoup
import csv
import os
import re
import sys
from datetime import datetime

BASE_URL = "https://www.eduardolosilla.es/quiniela/ayudas"

def get_soup(url):
    # Hybrid approach: Check if a local temp file exists (provided by Agent)
    # Map URL keywords to filenames
    filename = "temp_source.html"
    if "horarios" in url:
        filename = "horarios.html"
    elif "porcentajes" in url:
        filename = "porcentajes.html"
    elif "rachas" in url:
        filename = "rachas.html"
        
    temp_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
    if os.path.exists(temp_file):
        print(f"Reading from local temp file: {temp_file}", file=sys.stderr)
        try:
            with open(temp_file, "r", encoding="utf-8") as f:
                content = f.read()
            return BeautifulSoup(content, 'html.parser')
        except Exception as e:
            print(f"Error reading temp file {temp_file}: {e}", file=sys.stderr)

    print(f"Attempting to fetch {url}...", file=sys.stderr)
    sys.stderr.flush()
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return BeautifulSoup(response.content, 'html.parser')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        sys.stdout.flush()
        return None

def get_jornada_info(soup):
    """
    Attempts to find the current Jornada number.
    """
    # Try finding "Jornada X" in h1 or h2
    for tag in ['h1', 'h2', 'h3', 'title']:
        element = soup.find(tag)
        if element:
            text = element.get_text()
            match = re.search(r"Jornada\s+(\d+)", text, re.IGNORECASE)
            if match:
                return 2025, int(match.group(1))
    
    # Try finding in the whole text (first occurrence)
    match = re.search(r"Jornada\s+(\d+)", soup.get_text(), re.IGNORECASE)
    if match:
        return 2025, int(match.group(1))
        
    return 2025, 0

def scrape_matches_regex(soup):
    """
    Fallback method using regex on text content.
    Looks for lines like "1 TEAM - TEAM"
    """
    text = soup.get_text()
    matches = []
    # Regex for "1 Real Madrid - Barcelona" or "1 R.Madrid - Barcelona"
    # Handling "15 Rayo - At.Madrid"
    pattern = re.compile(r"^\s*(\d{1,2})\s+([A-Za-z0-9\.\s]+)\s+-\s+([A-Za-z0-9\.\s]+)", re.MULTILINE)
    
    found = pattern.findall(text)
    # Filter to ensure we have a sequence 1..15
    
    valid_matches = []
    expected_idx = 1
    
    for idx_str, home, away in found:
        try:
            idx = int(idx_str)
            if idx == expected_idx:
                valid_matches.append({
                    "MatchNumber": idx,
                    "HomeTeam": home.strip(),
                    "AwayTeam": away.strip(),
                    "Date": "Unknown"
                })
                expected_idx += 1
                if expected_idx > 15:
                    break
        except ValueError:
            continue
            
    return valid_matches

def scrape_matches():
    url = f"{BASE_URL}/horarios"
    print(f"Fetching {url}...")
    soup = get_soup(url)
    if not soup:
        return None, None

    year, jornada = get_jornada_info(soup)
    print(f"Jornada found: {jornada}")

    matches = []
    
    # Method 1: Table parsing
    tables = soup.find_all('table')
    print(f"Found {len(tables)} tables.")
    
    for i, table in enumerate(tables):
        rows = table.find_all('tr')
        if len(rows) >= 14: # Allow for headerless or small off-by-one
            # Try to parse this table
            temp_matches = []
            match_idx = 1
            for row in rows:
                cols = row.find_all('td')
                if not cols: continue
                texts = [c.get_text(strip=True) for c in cols]
                
                # Check if first col is index
                try:
                    if int(texts[0]) == match_idx:
                        # Found a match row
                        if len(texts) >= 3:
                            temp_matches.append({
                                "MatchNumber": match_idx,
                                "HomeTeam": texts[1],
                                "AwayTeam": texts[2],
                                "Date": texts[3] if len(texts) > 3 else "Unknown"
                            })
                            match_idx += 1
                except (ValueError, IndexError):
                    pass
            
            if len(temp_matches) >= 10: # If we found a good chunk of matches
                print(f"Table {i} looks like the match table.")
                matches = temp_matches
                break

    # Method 2: Regex Fallback
    if not matches or len(matches) < 14:
        print("Table parsing failed or incomplete. Trying regex fallback...")
        matches = scrape_matches_regex(soup)

    return matches, jornada

def scrape_percentages():
    url = f"{BASE_URL}/porcentajes"
    print(f"Fetching {url}...")
    soup = get_soup(url)
    if not soup:
        return {}

    percentages = {}
    tables = soup.find_all('table')
    
    target_table = None
    # Look for a table that has many rows and likely numbers
    for table in tables:
        rows = table.find_all('tr')
        if len(rows) >= 14:
            target_table = table
            # Simple heuristic: look for % symbol or just standard layout
            break # Take the first large table as candidate
            
    if target_table:
        rows = target_table.find_all('tr')
        match_idx = 1
        for row in rows:
            cols = row.find_all('td')
            texts = [c.get_text(strip=True).replace('%','').replace(',','.') for c in cols]
            
            # Look for the index
            found_idx = False
            col_idx = 0
            for i, text in enumerate(texts):
                if text.isdigit() and int(text) == match_idx:
                    found_idx = True
                    col_idx = i
                    break
            
            if found_idx:
                # Assume next 3 valid floats are our probs
                probs = []
                for text in texts[col_idx+1:]:
                    try:
                        val = float(text)
                        probs.append(val)
                        if len(probs) == 3: break
                    except ValueError:
                        continue
                
                if len(probs) == 3:
                    percentages[match_idx] = {
                        "Prob_1": probs[0],
                        "Prob_X": probs[1],
                        "Prob_2": probs[2]
                    }
                    match_idx += 1

    return percentages

def main():
    print("DEBUG: Starting scraper main function...", file=sys.stdout, flush=True)
    
    try:
        # Check for CSV first
        script_dir = os.path.dirname(os.path.abspath(__file__))
        csv_file = os.path.join(script_dir, "porcentajes.csv")
        print(f"DEBUG: Checking for CSV at {csv_file}", file=sys.stdout, flush=True)
        
        matches = []
        jornada = 42 # Default for CSV path
        
        if os.path.exists(csv_file):
            print("DEBUG: CSV file found. Parsing...", file=sys.stdout, flush=True)
            try:
                with open(csv_file, 'r', encoding='utf-8') as f:
                    reader = csv.reader(f, delimiter=';')
                    for row in reader:
                        if not row or len(row) < 3: continue
                        # Format: 1;BREST-PSG;3,25;8,95;87,8
                        try:
                            idx = int(row[0])
                            teams = row[1].split('-')
                            if len(teams) >= 2:
                                home = teams[0].strip()
                                away = teams[1].strip()
                            else:
                                home = row[1]
                                away = "?"
                            
                            # Parsing percentages
                            # p1, px, p2 are indices 2, 3, 4
                            def parse_float(s):
                                return float(s.replace(',', '.'))
                            
                            p1 = parse_float(row[2]) if len(row) > 2 else 0.0
                            px = parse_float(row[3]) if len(row) > 3 else 0.0
                            p2 = parse_float(row[4]) if len(row) > 4 else 0.0
                            
                            matches.append({
                                "MatchNumber": idx,
                                "HomeTeam": home,
                                "AwayTeam": away,
                                "Prob_1": p1,
                                "Prob_X": px,
                                "Prob_2": p2,
                                "Date": "Unknown"
                            })
                        except ValueError as e:
                            print(f"DEBUG: Skipping row {row}: {e}", file=sys.stdout, flush=True)
                
                print(f"DEBUG: Loaded {len(matches)} matches from CSV.", file=sys.stdout, flush=True)
                
            except Exception as e:
                print(f"DEBUG: Error reading CSV: {e}", file=sys.stdout, flush=True)
                
        if not matches:
             print("DEBUG: No matches from CSV. Attempting web scrape...", file=sys.stdout, flush=True)
             matches, jornada = scrape_matches()

        if not matches:
            print("ERROR: Could not find match data.", file=sys.stdout, flush=True)
            return

        print(f"DEBUG: Processing {len(matches)} matches for Jornada {jornada}.", file=sys.stdout, flush=True)

        full_data = matches
            
        # Save
        skill_dir = os.path.dirname(script_dir)
        base_dir = os.path.join(skill_dir, 'data')
        jornada_dir = os.path.join(base_dir, f"jornada_{jornada}")
        
        print(f"DEBUG: Creating directory {jornada_dir}", file=sys.stdout, flush=True)
        if not os.path.exists(jornada_dir):
            os.makedirs(jornada_dir)
            
        filepath = os.path.join(jornada_dir, "quiniela_data.csv")
        fieldnames = ["MatchNumber", "HomeTeam", "AwayTeam", "Date", "Prob_1", "Prob_X", "Prob_2"]
        
        print(f"DEBUG: Saving to {filepath}", file=sys.stdout, flush=True)
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(full_data)
            
        print(f"Successfully saved data to {filepath}", file=sys.stdout, flush=True)
    except Exception as e:
        print(f"CRITICAL EXCEPTION IN MAIN: {e}", file=sys.stdout, flush=True)
        import traceback
        traceback.print_exc(file=sys.stdout)

    # Generate Context Markdown (Parent Document)
    context_file = os.path.join(jornada_dir, "context.md")
    print(f"Generating parent document: {context_file}...", file=sys.stdout, flush=True)
    
    with open(context_file, 'w', encoding='utf-8') as f:
        f.write(f"# Análisis de Quiniela - Jornada {jornada}\n\n")
        f.write(f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        f.write("## Partidos y Probabilidades\n\n")
        f.write("| # | Local | Visitante | % 1 | % X | % 2 |\n")
        f.write("|---|---|---|---|---|---|\n")
        
        for m in full_data:
            f.write(f"| {m['MatchNumber']} | {m['HomeTeam']} | {m['AwayTeam']} | {m.get('Prob_1',0)} | {m.get('Prob_X',0)} | {m.get('Prob_2',0)} |\n")
            
        f.write("\n## Noticias y Rachas (Placeholder)\n")
        f.write("> [!NOTE]\n")
        f.write("> Aquí se puede incluir información extraída de la sección de análisis o rachas. Actualmente, se recomienda revisar manualmente enlaces de interés o usar el navegador para complementar esta información.\n")
        f.write(f"\n[Ver Análisis Completo](https://www.eduardolosilla.es/quiniela/ayudas/analisis)\n")
        f.write(f"[Ver Rachas](https://www.eduardolosilla.es/quiniela/ayudas/rachas)\n")

    print("Done.", file=sys.stdout, flush=True)

if __name__ == "__main__":
    main()
