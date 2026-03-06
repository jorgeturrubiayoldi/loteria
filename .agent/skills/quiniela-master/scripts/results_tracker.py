import requests
import csv
import os
import sys
import argparse
from datetime import datetime

"""
Results Tracker v1 - Quiniela Post-Mortem Generator
Compares predictions against actual results and generates analysis.
"""

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}


def load_predictions(pronostico_path):
    """Load predictions from a boleto CSV or markdown file."""
    predictions = {}

    if pronostico_path.endswith('.csv'):
        with open(pronostico_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                num = int(row.get("MatchNumber", 0))
                pred = row.get("Prediction", "").strip()
                if num and pred:
                    predictions[num] = pred
    elif pronostico_path.endswith('.md'):
        import re
        with open(pronostico_path, 'r', encoding='utf-8') as f:
            content = f.read()
        # Parse markdown tables: | 1 | Team - Team | **1X** | ...
        pattern = re.compile(
            r'\|\s*(\d{1,2})\s*\|[^|]+\|\s*\*?\*?([1X2MO\-\s]+)\*?\*?\s*\|',
            re.IGNORECASE
        )
        for match in pattern.finditer(content):
            num = int(match.group(1))
            pred = match.group(2).strip().replace(' ', '')
            predictions[num] = pred

    return predictions


def load_results_from_csv(results_path):
    """Load actual results from a CSV file."""
    results = {}
    with open(results_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            num = int(row.get("MatchNumber", 0))
            result = row.get("Result", "").strip()
            home = row.get("HomeTeam", "").strip()
            away = row.get("AwayTeam", "").strip()
            if num and result:
                results[num] = {
                    "result": result,
                    "home": home,
                    "away": away,
                }
    return results


def check_prediction(pred, actual):
    """Check if a prediction covers the actual result.
    pred can be '1', 'X', '2', '1X', 'X2', '12', '1X2', or pleno scores like '1-2'.
    actual is '1', 'X', '2', or a score for Pleno al 15.
    """
    pred = pred.upper().strip()
    actual = actual.upper().strip()

    # Direct match
    if actual in pred:
        return True

    # For pleno al 15 (scores like '1-2', 'M-1', etc.)
    if '-' in pred and '-' in actual:
        return pred == actual

    return False


def generate_postmortem(jornada, predictions, results, output_path):
    """Generate a post-mortem markdown report."""
    total = 0
    correct = 0
    failures = []
    successes = []

    for num in sorted(results.keys()):
        res = results[num]
        actual = res["result"]
        pred = predictions.get(num, "N/A")
        home = res.get("home", "?")
        away = res.get("away", "?")
        total += 1

        is_correct = check_prediction(pred, actual)
        if is_correct:
            correct += 1
            successes.append((num, home, away, pred, actual))
        else:
            failures.append((num, home, away, pred, actual))

    pct = (correct / total * 100) if total > 0 else 0

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(f"# Post-Mortem Jornada {jornada}\n\n")
        f.write(f"**Fecha del análisis**: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")

        # Score summary
        f.write(f"## Resultado: {correct}/{total} ({pct:.1f}%)\n\n")

        if pct >= 66:
            f.write("✅ **Buen resultado** — Por encima del 66% de aciertos.\n\n")
        elif pct >= 50:
            f.write("🟡 **Resultado mediocre** — Por debajo del umbral de premio.\n\n")
        else:
            f.write("❌ **Mal resultado** — Menos del 50% de aciertos.\n\n")

        # Detailed table
        f.write("## Detalle Partido a Partido\n\n")
        f.write("| # | Partido | Pronóstico | Resultado | ✅/❌ |\n")
        f.write("|---|---------|:----------:|:---------:|:----:|\n")

        for num in sorted(results.keys()):
            res = results[num]
            actual = res["result"]
            pred = predictions.get(num, "N/A")
            home = res.get("home", "?")
            away = res.get("away", "?")
            mark = "✅" if check_prediction(pred, actual) else "❌"
            f.write(f"| {num} | {home} - {away} | {pred} | {actual} | {mark} |\n")

        # Failure analysis
        if failures:
            f.write(f"\n## ❌ Análisis de Fallos ({len(failures)} errores)\n\n")
            for num, home, away, pred, actual in failures:
                f.write(f"- **Partido {num}** ({home}-{away}): "
                        f"Predijimos **{pred}**, salió **{actual}**\n")

        # Pattern detection
        f.write("\n## 📊 Patrones Detectados\n\n")

        home_preds = sum(1 for p in predictions.values() if '1' in p and '2' not in p and 'X' not in p)
        home_results = sum(1 for r in results.values() if r["result"] == "1")
        f.write(f"- **Sesgo local**: Predijimos {home_preds} victorias locales fijas, "
                f"hubo {home_results} reales.\n")

        segunda_failures = [f for f in failures if f[0] >= 10 and f[0] <= 14]
        f.write(f"- **Fallos en Segunda**: {len(segunda_failures)} de los {len(failures)} "
                f"errores fueron en partidos de Segunda División.\n")

        surprise_results = [f for f in failures
                            if f[3] == "1" and f[4] in ("X", "2")]
        f.write(f"- **Sorpresas (fijo local falló)**: {len(surprise_results)} partidos donde "
                f"el local era 'fijo' y no ganó.\n")

    print(f"[OK] Post-mortem saved to {output_path}")
    return correct, total


def main():
    parser = argparse.ArgumentParser(description='Quiniela Results Tracker & Post-Mortem Generator')
    parser.add_argument('--jornada', type=str, required=True, help='Jornada number')
    parser.add_argument('--results-csv', type=str, help='Path to results CSV (MatchNumber,HomeTeam,AwayTeam,Result)')
    parser.add_argument('--predictions', type=str, help='Path to prediction file (.csv or .md)')
    args = parser.parse_args()

    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))

    # Auto-detect paths if not specified
    jornada_dir = os.path.join(project_root, "pronosticos", f"jornada_{args.jornada}")

    if not os.path.exists(jornada_dir):
        print(f"[ERROR] Jornada directory not found: {jornada_dir}")
        sys.exit(1)

    # Find predictions file
    pred_path = args.predictions
    if not pred_path:
        candidates = [
            os.path.join(jornada_dir, "juego", "boleto_simple.csv"),
            os.path.join(jornada_dir, "juego", "boleto_final.csv"),
            os.path.join(jornada_dir, "juego", "pronostico_simple.md"),
            os.path.join(jornada_dir, "juego", "pronostico_v1.md"),
        ]
        for c in candidates:
            if os.path.exists(c):
                pred_path = c
                break

    if not pred_path or not os.path.exists(pred_path):
        print(f"[ERROR] No prediction file found for jornada {args.jornada}")
        sys.exit(1)

    print(f"[INFO] Using predictions from: {pred_path}")

    # Find or expect results CSV
    results_dir = os.path.join(jornada_dir, "resultados")
    os.makedirs(results_dir, exist_ok=True)

    results_path = args.results_csv or os.path.join(results_dir, "resultados.csv")

    if not os.path.exists(results_path):
        # Create a template
        template_path = results_path
        with open(template_path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=["MatchNumber", "HomeTeam", "AwayTeam", "Result"])
            writer.writeheader()
            # Try to load match list from stats.csv
            stats_path = os.path.join(jornada_dir, "datos", "stats.csv")
            if os.path.exists(stats_path):
                with open(stats_path, 'r', encoding='utf-8') as sf:
                    reader = csv.DictReader(sf)
                    for row in reader:
                        writer.writerow({
                            "MatchNumber": row.get("MatchNumber", ""),
                            "HomeTeam": row.get("HomeTeam", ""),
                            "AwayTeam": row.get("AwayTeam", ""),
                            "Result": "",
                        })

        print(f"[WARN] No results file found. Created template at: {template_path}")
        print(f"       Please fill in the 'Result' column (1, X, 2, or score for match 15).")
        sys.exit(0)

    # Load data
    predictions = load_predictions(pred_path)
    results = load_results_from_csv(results_path)

    if not predictions:
        print(f"[ERROR] Could not parse predictions from {pred_path}")
        sys.exit(1)

    if not results:
        print(f"[ERROR] Could not parse results from {results_path}")
        sys.exit(1)

    print(f"[INFO] Loaded {len(predictions)} predictions, {len(results)} results.")

    # Generate postmortem
    postmortem_path = os.path.join(jornada_dir, "postmortem.md")
    correct, total = generate_postmortem(args.jornada, predictions, results, postmortem_path)

    print(f"\n[DONE] Score: {correct}/{total} ({correct / total * 100:.1f}%)")


if __name__ == "__main__":
    main()
