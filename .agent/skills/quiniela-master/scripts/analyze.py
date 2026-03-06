import csv
import os

def analyze_predictions(jornada):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    skill_dir = os.path.dirname(script_dir)
    data_dir = os.path.join(skill_dir, 'data', f'jornada_{jornada}')
    csv_file = os.path.join(data_dir, 'quiniela_data.csv')
    output_file = os.path.join(data_dir, 'analysis.md')
    
    print(f"Reading {csv_file}...")
    
    if not os.path.exists(csv_file):
        print("Data file not found!")
        return

    predictions = []
    
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            m_num = row['MatchNumber']
            home = row['HomeTeam']
            away = row['AwayTeam']
            
            try:
                p1 = float(row['Prob_1'])
                px = float(row['Prob_X'])
                p2 = float(row['Prob_2'])
            except ValueError:
                p1, px, p2 = 0, 0, 0
                
            # Analysis Logic
            prediction = "1X2"
            reason = "Triple (Partido abierto)"
            confidence = "Baja"
            
            max_prob = max(p1, px, p2)
            
            if m_num == "15":
                prediction = "M-M" # Placeholder
                if p1 > p2: reason = f"Favorito Local ({p1}%)"
                else: reason = f"Favorito Visitante ({p2}%)"
                confidence = "Pleno"
            else:
                if max_prob >= 80:
                    if p1 == max_prob: prediction = "1"
                    elif px == max_prob: prediction = "X"
                    else: prediction = "2"
                    reason = f"Clarísimo Favorito (>80%): {max_prob}%"
                    confidence = "Alta (Fijo)"
                elif max_prob >= 60:
                    if p1 == max_prob: prediction = "1"
                    elif px == max_prob: prediction = "X"
                    else: prediction = "2"
                    reason = f"Favorito claro (>60%): {max_prob}%"
                    confidence = "Media-Alta"
                elif max_prob >= 45:
                    # Double chance
                    if p1 == max_prob: prediction = "1X"
                    elif p2 == max_prob: prediction = "X2"
                    else: prediction = "1X2" # Draw favorite is risky
                    reason = f"Ligero Favorito ({max_prob}%)"
                    confidence = "Media"
                    
                    # Correction for close calls
                    if abs(p1 - p2) < 10 and px > 25:
                        prediction = "1X2"
                        reason = "Partido muy igualado"
                else:
                    prediction = "1X2"
                    reason = "Sin favorito claro (<45%)"
                    confidence = "Baja (Triple)"
            
            predictions.append({
                "num": m_num,
                "match": f"{home} - {away}",
                "pred": prediction,
                "reason": reason,
                "conf": confidence,
                "p1": p1, "px": px, "p2": p2
            })
            
    # Write Analysis
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# Pronóstico Quiniela - Jornada {jornada}\n\n")
        f.write("| # | Partido | Pronóstico | Confianza | Razón | % 1 | % X | % 2 |\n")
        f.write("|---|---|---|---|---|---|---|---|\n")
        
        for p in predictions:
            f.write(f"| {p['num']} | {p['match']} | **{p['pred']}** | {p['conf']} | {p['reason']} | {p['p1']} | {p['px']} | {p['p2']} |\n")
            
        f.write("\n\n## Resumen de Fijos\n")
        fijos = [p for p in predictions if "Fijo" in p['conf']]
        if fijos:
            for p in fijos:
                f.write(f"- P{p['num']}: {p['match']} -> **{p['pred']}** ({p['reason']})\n")
        else:
            f.write("No hay fijos claros (>80%) esta jornada.\n")
            
    print(f"Analysis saved to {output_file}")

if __name__ == "__main__":
    analyze_predictions(42)
