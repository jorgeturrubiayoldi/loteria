console.log("Quiniela AI Loaded");

document.addEventListener('DOMContentLoaded', () => {
    fetchMatches();
});

async function fetchMatches() {
    const contentDiv = document.getElementById('content');
    contentDiv.innerHTML = '<p>Cargando partidos de la próxima jornada...</p>';

    try {
        const response = await fetch('/api/matches');
        const matches = await response.json();

        if (matches.length === 0) {
            contentDiv.innerHTML = '<p>No se encontraron partidos próximos.</p>';
            return;
        }

        renderMatches(matches);
    } catch (error) {
        console.error('Error fetching matches:', error);
        contentDiv.innerHTML = '<p>Error al cargar los datos. Por favor intenta de nuevo.</p>';
    }
}

function renderMatches(matches) {
    const contentDiv = document.getElementById('content');
    contentDiv.innerHTML = '';

    const grid = document.createElement('div');
    grid.className = 'quiniela-grid';

    // Header
    const headerRow = document.createElement('div');
    headerRow.className = 'match-row header';
    headerRow.innerHTML = `
        <div>Local</div>
        <div>Visitante</div>
        <div class="odds">Probabilidades (1 - X - 2)</div>
        <div class="prediction">Pronóstico</div>
    `;
    grid.appendChild(headerRow);

    matches.forEach(match => {
        const row = document.createElement('div');
        row.className = 'match-row';
        
        // Format probabilities as percentages
        const p1 = (match.probability_home * 100).toFixed(0);
        const pX = (match.probability_draw * 100).toFixed(0);
        const p2 = (match.probability_away * 100).toFixed(0);

        row.innerHTML = `
            <div class="team home">${match.home_team}</div>
            <div class="team away">${match.away_team}</div>
            <div class="odds-bar">
                <span class="p1" style="width: ${p1}%" title="1: ${p1}%">${p1}%</span>
                <span class="px" style="width: ${pX}%" title="X: ${pX}%">${pX}%</span>
                <span class="p2" style="width: ${p2}%" title="2: ${p2}%">${p2}%</span>
            </div>
            <div class="prediction-inputs">
                <label><input type="checkbox" name="p_${match.id}" value="1"> 1</label>
                <label><input type="checkbox" name="p_${match.id}" value="X"> X</label>
                <label><input type="checkbox" name="p_${match.id}" value="2"> 2</label>
            </div>
        `;
        grid.appendChild(row);
    });

    contentDiv.appendChild(grid);

    // Add submit button
    const btn = document.createElement('button');
    btn.textContent = 'Calcular Coste y Validar';
    btn.className = 'action-btn';
    btn.onclick = calculateCost;
    contentDiv.appendChild(btn);
}

function calculateCost() {
    const selected = document.querySelectorAll('input[type="checkbox"]:checked');
    const costPerBet = 0.75; // Standard Quiniela cost
    // Logic for multiple bets needs to count "doubles" and "triples" per match
    // Simple count for now
    alert(`Has seleccionado ${selected.length} signos.`);
}

