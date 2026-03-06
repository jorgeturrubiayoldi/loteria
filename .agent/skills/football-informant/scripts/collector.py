import requests
from bs4 import BeautifulSoup
import csv
import os
import re
import sys
import io
import argparse
from datetime import datetime

# URLs
HORARIOS_URL = "https://www.eduardolosilla.es/quiniela/ayudas/horarios"

# API endpoints (CSV format) - discovered from eduardolosilla.es
API_PROB_REAL = "https://api.eduardolosilla.es/servicios/v1/probabilidad_real?jornada={jornada}&temporada={temporada}&csv=true"
API_PORC_QUINIELISTA = "https://api.eduardolosilla.es/servicios/v1/porcentajes_quinielista?jornada={jornada}&temporada={temporada}&csv=true"
API_PORC_LAE = "https://api.eduardolosilla.es/servicios/v1/porcentajes_lae?jornada={jornada}&temporada={temporada}&csv=true"

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}


def get_current_temporada():
    """Determine current season year (e.g., 2026 for season 2025/2026)."""
    now = datetime.now()
    # Season starts in August. If we're in Jan-Jul, the season year is the current year.
    # If Aug-Dec, season year is next year.
    if now.month >= 8:
        return now.year + 1
    return now.year


def get_soup(url):
    """Fetch a URL and return BeautifulSoup, with local file fallback."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    temp_file = os.path.join(script_dir, "temp_source.html")

    if os.path.exists(temp_file):
        print(f"[INFO] Reading from local temp file: {temp_file}", file=sys.stderr)
        try:
            with open(temp_file, "r", encoding="utf-8") as f:
                content = f.read()
            return BeautifulSoup(content, 'html.parser')
        except Exception as e:
            print(f"[WARN] Error reading temp file: {e}", file=sys.stderr)

    print(f"[INFO] Fetching {url}...", file=sys.stderr)
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        return BeautifulSoup(response.content, 'html.parser')
    except Exception as e:
        print(f"[ERROR] Failed to fetch {url}: {e}", file=sys.stderr)
        return None


def fetch_api_csv(url):
    """Fetch CSV data from an API endpoint. Returns list of rows (lists)."""
    print(f"[INFO] Fetching API: {url}", file=sys.stderr)
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        text = response.text.strip()
        rows = []
        for line in text.split('\n'):
            line = line.strip()
            if not line:
                continue
            # CSV uses ; as separator and , for decimals
            parts = line.split(';')
            rows.append(parts)
        return rows
    except Exception as e:
        print(f"[ERROR] Failed to fetch API {url}: {e}", file=sys.stderr)
        return []


def parse_probability_row(parts):
    """Parse a probability CSV row. Returns (match_num, home, away, p1, pX, p2) or None."""
    if len(parts) < 5:
        return None
    try:
        match_num = int(parts[0].strip())
        teams_str = parts[1].strip()
        # Split teams by '-' but handle team names with '-' in them
        # Format is "LOCAL-VISITANTE"
        team_parts = teams_str.split('-', 1)
        if len(team_parts) != 2:
            return None
        home = team_parts[0].strip()
        away = team_parts[1].strip()
        # Parse probabilities (comma as decimal separator)
        p1 = float(parts[2].strip().replace(',', '.'))
        pX = float(parts[3].strip().replace(',', '.'))
        p2 = float(parts[4].strip().replace(',', '.'))
        return (match_num, home, away, p1, pX, p2)
    except (ValueError, IndexError) as e:
        return None


def fetch_probabilities(jornada, temporada):
    """Fetch all three probability sources and merge them."""
    prob_real = fetch_api_csv(API_PROB_REAL.format(jornada=jornada, temporada=temporada))
    porc_quinielista = fetch_api_csv(API_PORC_QUINIELISTA.format(jornada=jornada, temporada=temporada))
    porc_lae = fetch_api_csv(API_PORC_LAE.format(jornada=jornada, temporada=temporada))

    matches = {}

    # Parse probabilidad_real (primary source)
    for parts in prob_real:
        parsed = parse_probability_row(parts)
        if parsed:
            num, home, away, p1, pX, p2 = parsed
            matches[num] = {
                "MatchNumber": num,
                "HomeTeam": home,
                "AwayTeam": away,
                "Prob_Real_1": p1,
                "Prob_Real_X": pX,
                "Prob_Real_2": p2,
                "Prob_Quinielista_1": 0,
                "Prob_Quinielista_X": 0,
                "Prob_Quinielista_2": 0,
                "Prob_LAE_1": 0,
                "Prob_LAE_X": 0,
                "Prob_LAE_2": 0,
            }
            # Match 15 (Pleno al 15) may have extra fields for goal probs
            if num == 15 and len(parts) > 8:
                try:
                    matches[num]["Pleno15_Extra"] = ";".join(parts[5:])
                except:
                    pass

    # Parse porcentajes quinielista
    for parts in porc_quinielista:
        parsed = parse_probability_row(parts)
        if parsed:
            num, _, _, p1, pX, p2 = parsed
            if num in matches:
                matches[num]["Prob_Quinielista_1"] = p1
                matches[num]["Prob_Quinielista_X"] = pX
                matches[num]["Prob_Quinielista_2"] = p2

    # Parse porcentajes LAE
    for parts in porc_lae:
        parsed = parse_probability_row(parts)
        if parsed:
            num, _, _, p1, pX, p2 = parsed
            if num in matches:
                matches[num]["Prob_LAE_1"] = p1
                matches[num]["Prob_LAE_X"] = pX
                matches[num]["Prob_LAE_2"] = p2

    return matches


def scrape_matches_from_horarios(soup):
    """Extract match list from horarios page HTML."""
    text = soup.get_text()
    pattern = re.compile(r"^\s*(\d{1,2})\s+([^\n-]+?)\s+-\s+([^\n]+)", re.MULTILINE)
    found = pattern.findall(text)

    valid_matches = []
    current_match = 1

    for idx_str, home, away in found:
        try:
            home = home.strip()
            away = away.strip()
            if len(home) > 30 or len(away) > 30:
                continue
            idx = int(idx_str)
            if idx == current_match:
                valid_matches.append({
                    "MatchNumber": idx,
                    "HomeTeam": home,
                    "AwayTeam": away,
                })
                current_match += 1
                if current_match > 15:
                    break
        except ValueError:
            continue

    return valid_matches


def detect_competition_type(matches):
    """Detect if the jornada is Liga, European competition, or mixed."""
    spanish_teams = {
        "BARCELONA", "R.MADRID", "AT.MADRID", "SEVILLA", "BETIS", "R.SOCIEDAD",
        "VILLARREAL", "ATHLETIC", "ATH.CLUB", "CELTA", "MALLORCA", "GIRONA",
        "OSASUNA", "GETAFE", "RAYO", "ESPANYOL", "ALAVÉS", "ALAVES",
        "VALENCIA", "ELCHE", "LEVANTE", "ALMERÍA", "ALMERIA", "LAS PALMAS",
        "VALLADOLID", "OVIEDO", "R.OVIEDO", "CÁDIZ", "CADIZ",
        # Segunda División common teams
        "SPORTING", "RACING S.", "RACING", "ZARAGOZA", "R.ZARAGOZA",
        "EIBAR", "BURGOS", "CASTELLÓN", "CASTELLON", "MÁLAGA", "MALAGA",
        "ALBACETE", "MIRANDÉS", "MIRANDES", "TENERIFE", "HUESCA",
        "DEPORTIVO", "CÓRDOBA", "CORDOBA", "GRANADA", "LEGANÉS", "LEGANES",
        "ANDORRA", "ANDORRA FC", "C. LEONESA", "PONFERRADINA",
    }

    spanish_count = 0
    total = len(matches)
    for m in matches:
        home_upper = m.get("HomeTeam", "").upper()
        away_upper = m.get("AwayTeam", "").upper()
        if home_upper in spanish_teams or away_upper in spanish_teams:
            spanish_count += 1

    if total == 0:
        return "unknown"
    ratio = spanish_count / total
    if ratio > 0.7:
        return "liga_española"
    elif ratio < 0.3:
        return "europea"
    else:
        return "mixta"


def main():
    parser = argparse.ArgumentParser(description='Quiniela Data Collector v2 (con APIs)')
    parser.add_argument('--jornada', type=str, help='Jornada number', default=None)
    parser.add_argument('--temporada', type=int, help='Season year (e.g., 2026 for 2025/26)',
                        default=None)
    args = parser.parse_args()

    temporada = args.temporada or get_current_temporada()
    print(f"[INFO] Temporada: {temporada}", file=sys.stderr)

    # --- STEP 1: Get match list from API probabilities (most reliable) ---
    jornada_str = args.jornada
    matches_data = {}

    if jornada_str:
        print(f"[INFO] Fetching probabilities for Jornada {jornada_str}...", file=sys.stderr)
        matches_data = fetch_probabilities(jornada_str, temporada)

    # Fallback: if API returned no data, try scraping horarios page
    if not matches_data:
        print("[WARN] API returned no data. Falling back to scraping horarios page...", file=sys.stderr)
        soup = get_soup(HORARIOS_URL)
        if soup:
            h1 = soup.find('h1')
            if h1 and not jornada_str:
                match = re.search(r"Jornada\s+(\d+)", h1.get_text(), re.IGNORECASE)
                if match:
                    jornada_str = match.group(1)

            html_matches = scrape_matches_from_horarios(soup)
            if html_matches:
                for m in html_matches:
                    matches_data[m["MatchNumber"]] = {
                        **m,
                        "Prob_Real_1": 0, "Prob_Real_X": 0, "Prob_Real_2": 0,
                        "Prob_Quinielista_1": 0, "Prob_Quinielista_X": 0, "Prob_Quinielista_2": 0,
                        "Prob_LAE_1": 0, "Prob_LAE_X": 0, "Prob_LAE_2": 0,
                    }
                print(f"[WARN] Using HTML-scraped match list (no probability data available)")

    if not jornada_str:
        # Last resort: try to detect from API data
        print("[WARN] Could not determine jornada number. Using 'Unknown'.", file=sys.stderr)
        jornada_str = "Unknown"

    if not matches_data:
        print("[ERROR] Could not find match data from any source.")
        sys.exit(1)

    # Sort matches by number
    sorted_matches = [matches_data[k] for k in sorted(matches_data.keys())]

    print(f"\n[OK] Found {len(sorted_matches)} matches for Jornada {jornada_str}.")

    # Detect competition type
    comp_type = detect_competition_type(sorted_matches)
    print(f"[INFO] Competition type detected: {comp_type}")

    # --- STEP 2: Set up output directories ---
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, "../../../.."))

    # Verify we're in the right project
    if not os.path.exists(os.path.join(project_root, "pronosticos")):
        # Try alternate detection
        candidate = script_dir
        while candidate and len(candidate) > 5:
            if os.path.exists(os.path.join(candidate, "pronosticos")):
                project_root = candidate
                break
            candidate = os.path.dirname(candidate)

    print(f"[INFO] Project Root: {project_root}", file=sys.stderr)

    datos_dir = os.path.join(project_root, "pronosticos", f"jornada_{jornada_str}", "datos")
    os.makedirs(datos_dir, exist_ok=True)

    # --- STEP 3: Save stats.csv (enriched with probabilities) ---
    csv_path = os.path.join(datos_dir, "stats.csv")
    fieldnames = [
        "MatchNumber", "HomeTeam", "AwayTeam",
        "Prob_Real_1", "Prob_Real_X", "Prob_Real_2",
        "Prob_Quinielista_1", "Prob_Quinielista_X", "Prob_Quinielista_2",
        "Prob_LAE_1", "Prob_LAE_X", "Prob_LAE_2",
    ]

    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(sorted_matches)

    print(f"[OK] Saved stats to {csv_path}")

    # --- STEP 4: Generate context.md (intelligence dossier) ---
    context_path = os.path.join(datos_dir, "context.md")

    with open(context_path, 'w', encoding='utf-8') as f:
        f.write(f"# Informe de Inteligencia - Jornada {jornada_str}\n\n")
        f.write(f"**Generado el**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Temporada**: {temporada - 1}/{temporada}\n")
        f.write(f"**Tipo de competición**: {comp_type.upper()}\n\n")

        if comp_type == "europea":
            f.write("> [!WARNING]\n")
            f.write("> Esta jornada es de **competición europea**. "
                    "Los análisis de liga nacional NO aplican. "
                    "Considerar factor visitante fuerte en eliminatorias.\n\n")
        elif comp_type == "mixta":
            f.write("> [!IMPORTANT]\n")
            f.write("> Jornada **mixta** (Liga + Europa). Analizar cada partido según su contexto.\n\n")

        # Match table with probabilities
        f.write("## 1. Tabla de Partidos y Probabilidades\n\n")
        f.write("| # | Local | Visitante | Prob.Real (1-X-2) | Quinielista (1-X-2) | LAE (1-X-2) |\n")
        f.write("|---|-------|-----------|:-----------------:|:-------------------:|:-----------:|\n")

        for m in sorted_matches:
            pr = f"{m.get('Prob_Real_1', 0)}-{m.get('Prob_Real_X', 0)}-{m.get('Prob_Real_2', 0)}"
            pq = f"{m.get('Prob_Quinielista_1', 0)}-{m.get('Prob_Quinielista_X', 0)}-{m.get('Prob_Quinielista_2', 0)}"
            pl = f"{m.get('Prob_LAE_1', 0)}-{m.get('Prob_LAE_X', 0)}-{m.get('Prob_LAE_2', 0)}"
            f.write(f"| {m['MatchNumber']} | {m['HomeTeam']} | {m['AwayTeam']} | {pr} | {pq} | {pl} |\n")

        # Analysis hints
        f.write("\n## 2. Análisis Automático de Probabilidades\n\n")

        fijos = []
        dobles = []
        triples = []

        for m in sorted_matches:
            if m["MatchNumber"] == 15:
                continue  # Pleno al 15 needs separate treatment
            p1 = m.get("Prob_Real_1", 0)
            pX = m.get("Prob_Real_X", 0)
            p2 = m.get("Prob_Real_2", 0)
            max_prob = max(p1, pX, p2)
            home = m["HomeTeam"]
            away = m["AwayTeam"]
            num = m["MatchNumber"]

            if max_prob >= 55:
                sign = "1" if p1 == max_prob else ("X" if pX == max_prob else "2")
                fijos.append(f"- **Partido {num}** ({home}-{away}): **{sign}** ({max_prob}%)")
            elif max_prob >= 40:
                # Double: top 2 signs
                probs = [("1", p1), ("X", pX), ("2", p2)]
                probs.sort(key=lambda x: x[1], reverse=True)
                signs = probs[0][0] + probs[1][0]
                dobles.append(f"- **Partido {num}** ({home}-{away}): **{signs}** ({probs[0][1]}%/{probs[1][1]}%)")
            else:
                triples.append(f"- **Partido {num}** ({home}-{away}): **1X2** (muy igualado: {p1}%/{pX}%/{p2}%)")

        if fijos:
            f.write("### 🟢 Candidatos a FIJO (>55% probabilidad real)\n")
            for line in fijos:
                f.write(f"{line}\n")
            f.write("\n")

        if dobles:
            f.write("### 🟡 Candidatos a DOBLE (40-55% máximo)\n")
            for line in dobles:
                f.write(f"{line}\n")
            f.write("\n")

        if triples:
            f.write("### 🔴 Candidatos a TRIPLE (<40% máximo, muy igualado)\n")
            for line in triples:
                f.write(f"{line}\n")
            f.write("\n")

        # Injury / News section (to be filled by agent)
        f.write("## 3. Última Hora y Lesiones\n\n")
        f.write("> [!TIP]\n")
        f.write("> El agente debe completar esta sección con búsquedas web.\n\n")

        for m in sorted_matches:
            f.write(f"### {m['MatchNumber']}. {m['HomeTeam']} vs {m['AwayTeam']}\n")
            f.write("- [ ] Buscar últimas noticias y bajas.\n\n")

    print(f"[OK] Intelligence dossier created at {context_path}")
    print(f"\n[DONE] Collector v2 finished successfully for Jornada {jornada_str}.")


if __name__ == "__main__":
    main()
