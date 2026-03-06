# Post-Mortem Jornada 45

**Fecha del análisis**: 2026-03-06
**Jornada**: 45 (28 Feb - 2 Mar 2026)
**Tipo**: Liga Española (Primera + Segunda)

---

## 🏆 Resultados por Boleto

| Boleto | Aciertos | Porcentaje | Valoración |
|--------|:--------:|:----------:|:----------:|
| **Lógica** | 7/15 | 46.7% | ❌ Malo |
| **Corazonada** | 6/15 | 40.0% | ❌ Malo |
| **Dobles** (mejor combo D) | 7/15 | 46.7% | ❌ Malo |

> **Ningún boleto alcanzó el mínimo para premio (10 aciertos).**

---

## 📋 Detalle Partido a Partido

| # | Partido | Resultado | Lógica | ✅/❌ | Corazonada | ✅/❌ | Dobles | ✅/❌ |
|---|---------|:---------:|:------:|:----:|:----------:|:----:|:------:|:----:|
| 1 | RAYO - ATH.CLUB | **X** | X | ✅ | 1 | ❌ | 1X | ✅ |
| 2 | BARCELONA - VILLARREAL | **1** | 1 | ✅ | 1 | ✅ | 1 | ✅ |
| 3 | MALLORCA - R.SOCIEDAD | **2** | 2 | ✅ | X | ❌ | X2 | ✅ |
| 4 | R.OVIEDO - AT.MADRID | **2** | 2 | ✅ | 2 | ✅ | 2 | ✅ |
| 5 | ELCHE - ESPANYOL | **X** | 1 | ❌ | 1 | ❌ | 1 | ❌ |
| 6 | VALENCIA - OSASUNA | **1** | 1 | ✅ | X | ❌ | 1 | ✅ |
| 7 | GIRONA - CELTA | **2** | 1 | ❌ | 2 | ✅ | 1 | ❌ |
| 8 | R.MADRID - GETAFE | **2** | 1 | ❌ | 1 | ❌ | 1 | ❌ |
| 9 | R.ZARAGOZA - BURGOS | **2** | X | ❌ | 2 | ✅ | X | ❌ |
| 10 | GRANADA - MÁLAGA | **2** | 1 | ❌ | 1 | ❌ | 1 | ❌ |
| 11 | CASTELLÓN - RACING S. | **2** | 1 | ❌ | 1 | ❌ | 1 | ❌ |
| 12 | SPORTING - LEGANÉS | **X** | 1 | ❌ | 1 | ❌ | 1 | ❌ |
| 13 | C. LEONESA - LAS PALMAS | **2** | 2 | ✅ | 2 | ✅ | 2 | ✅ |
| 14 | EIBAR - CÁDIZ | **1** | 1 | ✅ | 1 | ✅ | 1 | ✅ |
| 15 | BETIS - SEVILLA | **2-2** | X | ❌ | 2 | ❌* | 1-1 | ❌ |

*\*La corazonada acertó el signo (2→victoria visitante) pero el Pleno requiere marcador exacto.*

---

## 🔍 Análisis de los Fallos Críticos

### 🚨 SORPRESÓN: Real Madrid 0 - Getafe 1 (Resultado: 2)
- **Prob.Real**: 73.3% victoria local → **¡El fijo más claro falló!**
- **Quinielista**: 96% en local → Nadie lo esperaba
- Lección: Incluso los fijos de >70% pueden fallar. El Getafe en modo "catenaccio" dio la campanada.

### 🚨 MASACRE DE VISITANTES: 7 victorias visitantes en 14 partidos
- **Resultados reales**: 3 locales (1), 3 empates (X), **8 visitantes (2)** + Pleno 2-2
- **Predijimos (Lógica)**: 9 locales, 2 visitantes, 3 empates
- El desfase es BRUTAL: predijimos 9 locales pero solo hubo 3

### ❌ Partidos donde el LOCAL era FIJO y perdió (6/9 fijos locales fallaron):
| Partido | Prob.Real Local | Predicho | Real |
|---------|:--------------:|:--------:|:----:|
| Elche - Espanyol | 39.3% | 1 | **X** |
| Girona - Celta | 37.8% | 1 | **2** |
| R.Madrid - Getafe | 73.3% | 1 | **2** |
| Granada - Málaga | 41.3% | 1 | **2** |
| Castellón - Racing S. | 55.6% | 1 | **2** |
| Sporting - Leganés | 45.4% | 1 | **X** |

---

## 📊 Patrones Detectados

### 1. Sesgo LOCAL masivo
- **Predijimos**: 9 victorias locales fijas (Lógica)
- **Reales**: Solo 3 victorias locales
- **Regla violada**: La regla dice "máximo 5 fijo locales" pero pusimos realmente 9 signos "1" (contando los que no eran estrictamente "fijo" pero sí "1 simple")
- **Acción**: Ser mucho más estricto. Máximo 4-5 signos "1" en la columna completa.

### 2. Segunda División: Impredecible (como siempre)
- **Partidos 9-14** (Segunda): Acertamos solo **2 de 6** (Eibar y Las Palmas)
- Castellón (55.6% Prob.Real como local) PERDIÓ en casa
- Sporting (45.4%, Quinielista 67.3%) empató
- Zaragoza-Burgos: predijimos X pero ganó Burgos
- **Acción**: SIEMPRE usar dobles en Segunda. Nunca más de 1-2 fijos.

### 3. Jornada de sorpresas extremas
- **0 acertantes de 14** en toda España
- Solo 35 acertantes de 13
- Era una jornada donde NADIE acertó, lo cual indica que fue estadísticamente anómala

### 4. Los 2 dobles del boleto_dobles acertaron (1X y X2)
- El formato con dobles fue correcto para esos partidos
- Pero los 13 fijos restantes tuvieron 6 fallos, lo que anuló la ventaja

### 5. Pleno al 15 (Betis-Sevilla)
- Resultado real: **2-2**
- Lógica predijo X (acertó el signo empate... pero el pleno pide marcador exacto)
- Próxima vez: analizar más los goles esperados

---

## 🎯 Lecciones para la Próxima Jornada

| Lección | Prioridad | Acción Concreta |
|---------|:---------:|-----------------|
| Reducir sesgo local | 🔴 CRÍTICA | Máximo 4 signos "1" fijos. Si hay más candidatos, convertir en doble 1X |
| Segunda es caos | 🔴 CRÍTICA | Máximo 1 fijo en Segunda. El resto SIEMPRE dobles |
| Los "fijos" de >70% pueden fallar | 🟡 ALTA | Incluso R.Madrid-Getafe al 73% falló. Considerar dobles en "superfijos" si el rival es especialista defensivo |
| Más dobles = más cobertura | 🟡 ALTA | Si el presupuesto lo permite, 3-4 dobles en vez de 2 |
| Analizar rachas de visitantes | 🟡 ALTA | Antes de cada jornada, revisar si hay tendencia de victorias visitantes |
| Pleno: usar datos de goles esperados | 🟢 MEDIA | No solo predecir signo sino calcular marcador más probable |

---

## 📈 Histórico de Aciertos

| Jornada | Aciertos (Lógica) | Aciertos (Corazonada) | Nota |
|---------|:------------------:|:---------------------:|------|
| J45 | 7/15 (46.7%) | 6/15 (40.0%) | Jornada de sorpresas extremas |

> *Se irá completando con las próximas jornadas para detectar tendencias.*
