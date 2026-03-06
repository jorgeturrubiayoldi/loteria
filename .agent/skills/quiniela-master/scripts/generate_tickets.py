import csv
import os

def generate_tickets(jornada):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    skill_dir = os.path.dirname(script_dir)
    data_dir = os.path.join(skill_dir, 'data', f'jornada_{jornada}')
    csv_file = os.path.join(data_dir, 'quiniela_data.csv')
    output_file = os.path.join(data_dir, 'boleto_final.md')
    
    if not os.path.exists(csv_file):
        print("Data file not found!")
        return

    matches = []
    with open(csv_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            matches.append(row)
            
    # Strategy: Multiple Bet
    # 1. Identify Fixed (>80%)
    # 2. Identify Doubles (>50%)
    # 3. Rest Triples
    
    ticket_columns = []
    
    # 1. Simple (Most likely)
    simple_col = []
    # 2. Multiple (Covering risks)
    multiple_col = []
    
    cost_doubles = 0
    cost_triples = 0
    
    for m in matches:
        try:
            p1 = float(m['Prob_1'])
            px = float(m['Prob_X'])
            p2 = float(m['Prob_2'])
        except:
            p1, px, p2 = 0, 0, 0
            
        m_num = m['MatchNumber']
        
        # Simple Logic
        if p1 >= px and p1 >= p2: simple_sign = "1"
        elif px >= p1 and px >= p2: simple_sign = "X"
        else: simple_sign = "2"
        
        if m_num == "15":
            # Pleno al 15 logic (simplified M-M or specific)
            # Just take the simple sign for now or "M" if high scoring?
            # Let's keep it simple: 1, X, 2 mapped to goals? 
            # Actually Pleno is Goals. Let's assume M-1 if 1 is strong, 1-1 if X, 1-M if 2.
            # For this script, we'll just put the sign for reference.
            simple_col.append(f"P15: {simple_sign}")
            multiple_col.append(f"P15: {simple_sign}") 
            continue

        simple_col.append(simple_sign)

        # Multiple Logic
        probs = {'1': p1, 'X': px, '2': p2}
        sorted_probs = sorted(probs.items(), key=lambda x: x[1], reverse=True)
        
        first = sorted_probs[0]
        second = sorted_probs[1]
        
        sign = first[0]
        
        if first[1] > 80:
            # Fixed
            pass
        elif first[1] + second[1] > 85:
            # Double
            sign += second[0]
            # Order canonical: 1X, 12, X2
            if '1' in sign and 'X' in sign: sign = '1X'
            elif '1' in sign and '2' in sign: sign = '12'
            elif 'X' in sign and '2' in sign: sign = 'X2'
            cost_doubles += 1
        else:
            # Triple
            sign = '1X2'
            cost_triples += 1
            
        multiple_col.append(sign)

    # Calculate Cost
    # Cost = 2^doubles * 3^triples * 0.75 EUR
    bets = (2**cost_doubles) * (3**cost_triples)
    price = bets * 0.75
    
    # Write Output
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"# Boleto Quiniela - Jornada {jornada}\n\n")
        f.write("## Resumen de Apuesta (Múltiple)\n")
        f.write(f"- **Dobles**: {cost_doubles}\n")
        f.write(f"- **Triples**: {cost_triples}\n")
        f.write(f"- **Apuestas**: {bets}\n")
        f.write(f"- **Precio Estimado**: {price:.2f} €\n\n")
        
        f.write("| # | Partido | Simple (Probable) | Múltiple (Estrategia) |\n")
        f.write("|---|---|---|---|\n")
        
        for i, m in enumerate(matches):
            if i >= 14: break # Handle P15 separate
            f.write(f"| {m['MatchNumber']} | {m['HomeTeam']} - {m['AwayTeam']} | {simple_col[i]} | **{multiple_col[i]}** |\n")
            
        # P15
        p15 = matches[14]
        f.write(f"| 15 | {p15['HomeTeam']} - {p15['AwayTeam']} | {simple_col[14]} | {multiple_col[14]} |\n")
        
    print(f"Ticket generated at {output_file}")

if __name__ == "__main__":
    generate_tickets(42)
