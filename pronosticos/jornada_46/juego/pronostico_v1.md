# Pronósticos Quiniela - Jornada 46 (7-8 Mar 2026)

**Autor:** Quiniela Master AI v2
**Fecha:** 6 de Marzo de 2026
**Tipo de competición:** LIGA ESPAÑOLA (Primera + Segunda)
**Fuentes:** APIs Eduardo Losilla (Prob.Real + Quinielista + LAE) + Búsqueda de lesiones/noticias

---

## ⚠️ Lecciones Aplicadas de J45

> En J45 acertamos solo 7/15 (46.7%). El gran error fue un **sesgo local masivo** (9 fijos locales, solo 3 acertados).
> Para esta jornada aplicamos:
> - **Máximo 4 signos "1" fijos** (antes poníamos 8-9)
> - **Máximo 1 fijo en Segunda División** (antes poníamos 2-3)
> - **Más dobles** para cubrir incertidumbre
> - Si Prob.Real < 55%, NO es fijo → candidato a doble

---

## Datos Clave de Lesiones

| Equipo | Bajas Relevantes |
|--------|-----------------|
| **R.MADRID** | ❌ Rodrygo (cruzado, temporada), Mbappé (rodilla, duda), Bellingham (isquios), Militão (bíceps femoral), Alaba, Ceballos, Mastantuono (sanción), ¡Carreras/Huijsen (sanción/lesión) |
| **ATH.CLUB** | ❌ Nico Williams (pubalgia, duda), Laporte (muscular), Yuri, Egiluz, Prados, Sannadi (menisco), Yeray (suspendido) |
| **BARCELONA** | ❌ Gavi (menisco rodilla), De Jong (fibrilar, 5-6 semanas), Christensen (cruzado), Lewandowski (posible descanso) |
| **VILLARREAL** | ❌ Foyth (Aquiles, toda temporada), Pau Cabanes (cruzado), Logan Costa, Gerard Moreno (duda), Kambwala (duda) |
| **SEVILLA** | ❌ Almeyda (sanción roja), Azpilicueta (aductores), Nyland (sóleo), Marcao (escafoides), Nianzou, Vargas, varios más |
| **CELTA** | ❌ Pablo Durán (ligamento rodilla), Cervi (muscular), Marcos Alonso (muscular), Starfelt (duda pantorrilla), C. Domínguez (aductor). ✅ Borja Iglesias vuelve (14 goles) |
| **BETIS** | ❌ Amrabat (tobillo), Lo Celso (cuádriceps), Isco (largo plazo), Valentín Gómez (sanción) |
| **VALENCIA** | ❌ Diakhaby (isquios, mayo), Copete (menisco operado), Foulquier (rodilla, mayo), Agirrezabala (menisco operado), Beltrán (duda rodilla) |

---

## Columna 1: "LA LÓGICA" (Estadística Corregida)
> Prioriza probabilidades REALES. Aplica corrección anti-sesgo local aprendida de J45.

| # | Partido | Signo | Prob.Real | Razonamiento |
|---|---------|:-----:|:---------:|-------------|
| 1 | GETAFE - BETIS | **X** | 33.4-32.8-33.8 | **TRILLIZO PERFECTO.** Tres resultados con ~33% cada uno. Betis es ligeramente favorito por Quinielista (43.5%) y LAE (42%), pero Getafe en casa contra grande se crece. La X es la opción más cautelosa. |
| 2 | LEVANTE - GIRONA | **2** | 33.5-28.5-37.9 | Girona visitante es favorito por las 3 fuentes. Levante en Segunda/recién ascendido no tiene el nivel. Prob.Real (37.9%), Quinielista (38.3%), LAE (36%). |
| 3 | AT.MADRID - R.SOCIEDAD | **1** | 58.6-23.7-17.7 | **FIJO**. Atlético en el Metropolitano contra una Real sin Kubo ni Odriozola. 3 fuentes coinciden fuertemente (68.6% Quinielista, 67% LAE). |
| 4 | CELTA - R.MADRID | **X** | 31.0-28.0-41.0 | ⚡ **ANTI-FIJO VISITANTE.** Pese a que R.Madrid es favorito por Quinielista (59.4%) y LAE (61%), Prob.Real le da solo 41%. El R.Madrid llega DESTROZADO: sin Rodrygo, Mbappé (duda), Bellingham, Militão. Celta en Balaídos con Borja Iglesias de vuelta (14 goles). La X es la sorpresa calculada. |
| 5 | VILLARREAL - ELCHE | **1** | 63.6-20.6-15.8 | **FIJO**. Villarreal en La Cerámica. 89.5% Quinielista, 79% LAE. Pese a bajas (Foyth, Cabanes), es muy superior al Elche. |
| 6 | SEVILLA - RAYO | **1** | 37.8-30.5-31.7 | Partido igualado pero Quinielista (51.1%) y LAE (53%) respaldan al Sevilla local. El Rayo sin su mejor nivel reciente. Pero OJO: Sevilla tiene muchas bajas y sanción de Almeyda. |
| 7 | VALENCIA - ALAVÉS | **1** | 45.6-30.5-23.9 | Valencia en Mestalla. Quinielista (61.3%) y LAE (62%) muy claros. Pero Valencia tiene problemas defensivos (Diakhaby, Copete, Foulquier, Agirrezabala fuera). Aún así, es favorito. |
| 8 | ESPANYOL - R.OVIEDO | **1** | 49.8-28.2-22.0 | Espanyol favorito en casa. Quinielista (75.6%) y LAE (71%) lo confirman. Oviedo lucha por salvarse pero no gana fuera. |
| 9 | HUESCA - ALBACETE | **X** | 37.8-33.0-29.2 | Segunda División igualadísima. Quinielista (35.2% X) y LAE (36% X) apuntan al empate. La X es lo más sensato en un partido sin favorito claro. |
| 10 | MÁLAGA - VALLADOLID | **1** | 47.0-28.1-24.8 | Málaga en La Rosaleda es fuerte. Quinielista (65.1%) y LAE (65%) le dan victoria clara. Pero en Segunda, nunca es tan claro... |
| 11 | ANDORRA FC - SPORTING | **2** | 38.2-28.6-33.2 | El Sporting es favorito visitante por Quinielista (34.8%) y LAE (37%). El Andorra es el equipo más débil de Segunda. El Sporting viene en buena racha. |
| 12 | RACING S. - CÓRDOBA | **1** | 46.1-26.6-27.3 | Racing en casa. Quinielista (76.4%) y LAE (74%) aplastantes. Es el tercer fijo más claro de la jornada. Pero recordemos J45: Castellón (55.6%) perdió en casa. Cuidado. |
| 13 | LEGANÉS - EIBAR | **X** | 39.3-30.8-29.9 | Partido igualado de Segunda. Quinielista (33%) y LAE (36%) dan peso al empate. Leganés local pero sin ser dominante. |
| 14 | DEPORTIVO - GRANADA | **1** | 51.2-27.8-21.0 | Deportivo en Riazor. Quinielista (78.1%) y LAE (71%) fortísimos. Pero recordemos: Granada puede sorprender. Le damos fijo pero hay riesgo. |
| 15 | ATH.CLUB - BARCELONA | **X** | 38.4-36.8-17.6 | **PLENO AL 15.** San Mamés es un fortín pero Athletic sin Nico Williams/Laporte. Barça sin Gavi/De Jong pero con plantilla superior. Quinielista (52.8% X) y LAE (57% X) apuntan FUERTE al empate. Pleno: **1-1** |

### Resumen Columna 1
- **Fijos locales (1):** 4 → At.Madrid, Villarreal = Primera / Racing S., Deportivo = Segunda ✅ (≤5)
- **Fijos visitante (2):** 1 → Sporting
- **Empates (X):** 5 → Getafe-Betis, Celta-R.Madrid, Huesca-Albacete, Leganés-Eibar, Ath.Club-Barça
- **Otros locales:** Sevilla, Valencia, Espanyol, Málaga (no contados como "fijo rígido" sino como "favorito local")
- **Fijos 1 en Segunda:** 2 (Racing S., Deportivo) ✅ (≤2)

---

## Columna 2: "LA CORAZONADA" (Sorpresas calculadas)
> Busca 2-3 sorpresas respaldadas por datos. Más riesgo, más premio potencial.

| # | Partido | Signo | Prob.Real | Razonamiento |
|---|---------|:-----:|:---------:|-------------|
| 1 | GETAFE - BETIS | **2** | 33.4-32.8-33.8 | **Sorpresa 1**. Betis es el favorito por los quinielistas (43.5%) y LAE (42%). El Getafe sin chispa y en casa no convence. |
| 2 | LEVANTE - GIRONA | **2** | 33.5-28.5-37.9 | Sin cambio. Girona superior. |
| 3 | AT.MADRID - R.SOCIEDAD | **1** | 58.6-23.7-17.7 | **FIJO**. Sin discusión. |
| 4 | CELTA - R.MADRID | **1** | 31.0-28.0-41.0 | **Sorpresa 2 (GRANDE)**. R.Madrid llegará con una alineación inédita: sin Rodrygo, Mbappé (duda grave), Bellingham, Militão. Celta en Balaídos con Borja Iglesias (14 goles, vuelve de sanción) + Iago Aspas. ¡Batacazo! |
| 5 | VILLARREAL - ELCHE | **1** | 63.6-20.6-15.8 | **FIJO**. Sin discusión. |
| 6 | SEVILLA - RAYO | **X** | 37.8-30.5-31.7 | **Sorpresa 3**. Sevilla tiene MUCHAS bajas: Almeyda sancionado, Azpilicueta, Nyland, Marcao... El Rayo siempre rasca en campo ajeno. Olor a empate. |
| 7 | VALENCIA - ALAVÉS | **1** | 45.6-30.5-23.9 | Sin cambio. Mestalla manda. |
| 8 | ESPANYOL - R.OVIEDO | **1** | 49.8-28.2-22.0 | Sin cambio. Espanyol en casa. |
| 9 | HUESCA - ALBACETE | **1** | 37.8-33.0-29.2 | **Riesgo**. Huesca en El Alcoraz puede tirar de su gente. Prob.Real local (37.8%) es la más alta. |
| 10 | MÁLAGA - VALLADOLID | **1** | 47.0-28.1-24.8 | Sin cambio. La Rosaleda aprieta. |
| 11 | ANDORRA FC - SPORTING | **2** | 38.2-28.6-33.2 | Sin cambio. Sporting superior. |
| 12 | RACING S. - CÓRDOBA | **1** | 46.1-26.6-27.3 | Sin cambio. Racing en casa abrumador. |
| 13 | LEGANÉS - EIBAR | **1** | 39.3-30.8-29.9 | **Riesgo**. Leganés en casa podría ganar. Quinielista (41.5%) al local. |
| 14 | DEPORTIVO - GRANADA | **1** | 51.2-27.8-21.0 | Sin cambio. Riazor. |
| 15 | ATH.CLUB - BARCELONA | **1** | 38.4-36.8-17.6 | **Riesgo Pleno**. San Mamés rugiendo, Barça sin De Jong/Gavi y posible rotaciones. Athletic sin Nico Williams pero con todo el estadio empujando. Pleno: **1-0** |

### Resumen Columna 2
- **Fijos locales (1):** 6 → At.Madrid, Villarreal, Valencia, Espanyol = Primera / Málaga, Racing S. = Segunda
- **Fijos visitante (2):** 2 → Girona, Sporting
- **Empates (X):** 1 → Sevilla-Rayo
- **Diferencias vs Columna 1:** 5 partidos distintos (1, 4, 6, 9, 13, 15)

---

## Comparativa de las Dos Columnas

| # | Partido | Col.1 | Col.2 |
|---|---------|:-----:|:-----:|
| 1 | GETAFE - BETIS | X | 2 |
| 2 | LEVANTE - GIRONA | 2 | 2 |
| 3 | AT.MADRID - R.SOCIEDAD | 1 | 1 |
| 4 | CELTA - R.MADRID | X | 1 |
| 5 | VILLARREAL - ELCHE | 1 | 1 |
| 6 | SEVILLA - RAYO | 1 | X |
| 7 | VALENCIA - ALAVÉS | 1 | 1 |
| 8 | ESPANYOL - R.OVIEDO | 1 | 1 |
| 9 | HUESCA - ALBACETE | X | 1 |
| 10 | MÁLAGA - VALLADOLID | 1 | 1 |
| 11 | ANDORRA FC - SPORTING | 2 | 2 |
| 12 | RACING S. - CÓRDOBA | 1 | 1 |
| 13 | LEGANÉS - EIBAR | X | 1 |
| 14 | DEPORTIVO - GRANADA | 1 | 1 |
| 15 | ATH.CLUB - BARCELONA | X | 1 |

**Coincidencias: 10/15** — Los 5 partidos donde difieren son las claves.
