# 📊 REPORT ANALISI INVESTIMENTI AIRBNB - SICILIA

**Data Report:** 2 Dicembre 2025  
**Fonte Dati:** listings.csv, reviews.csv  
**Obiettivo:** Analisi strategica per investimenti in proprietà turistiche (B&B, case vacanza, piccoli hotel) in Sicilia

---

## 📋 INDICE

1. [Executive Summary](#executive-summary)
2. [Metodologia e Pulizia Dati](#metodologia-e-pulizia-dati)
3. [Analisi Macro - Province](#analisi-macro---province)
4. [Analisi Micro - Località Turistiche](#analisi-micro---località-turistiche)
5. [Analisi per Tipologia (Room Type)](#analisi-per-tipologia-room-type)
6. [Lista Completa 40 Grafici](#lista-completa-40-grafici)
7. [Raccomandazioni Strategiche](#raccomandazioni-strategiche)
8. [Conclusioni](#conclusioni)

---

## 🎯 Executive Summary

Questo report presenta un'analisi approfondita del mercato Airbnb in Sicilia, finalizzata a identificare le migliori opportunità di investimento in proprietà turistiche. L'analisi è strutturata su due livelli:

- **Livello 1 (Macro):** Confronto tra le 9 province siciliane
- **Livello 2 (Micro):** Focus su 15+ località turistiche chiave

### KPI Principali Analizzati
| KPI | Descrizione |
|-----|-------------|
| **ROI Stimato** | Prezzo × Recensioni Annuali |
| **Saturazione** | Totale Recensioni / Numero Annunci |
| **Score Opportunità** | Indice composito (bassa saturazione + alto ROI + bassa competizione) |
| **% Superhost** | Percentuale host certificati |
| **Concentrazione Host** | Media annunci per host |

---

## 🧹 Metodologia e Pulizia Dati

### Dataset Utilizzati
- **listings.csv:** Dati degli annunci Airbnb
- **reviews.csv:** Dati delle recensioni

### Operazioni di Pulizia Effettuate

#### 1. Conversione Prezzi
```
- Rimozione simbolo '$' dalla colonna price
- Conversione da stringa a float
- Gestione valori nulli/invalidi
```

#### 2. Conversione Date
```
- Conversione colonne date in formato datetime
- Estrazione anno, mese, giorno della settimana
- Gestione date mancanti o malformate
```

#### 3. Rimozione Duplicati
```
- Identificazione e rimozione record duplicati
- Verifica integrità referenziale tra datasets
```

#### 4. Gestione Valori Nulli
```
- Analisi percentuale valori nulli per colonna
- Strategia di imputazione o esclusione
- Documentazione record esclusi
```

#### 5. Mappatura Geografica
```
- Mappatura annunci → 9 Province Siciliane
- Mappatura annunci → 15+ Località Turistiche
- Basata su: neighbourhood, neighbourhood_group, name
```

### Province Siciliane Mappate (9)
1. Agrigento
2. Caltanissetta
3. Catania
4. Enna
5. Messina
6. Palermo
7. Ragusa
8. Siracusa
9. Trapani

### Località Turistiche Chiave (15+)
| Provincia | Località |
|-----------|----------|
| Messina | Taormina, Isole Eolie, Milazzo |
| Palermo | Cefalù, Mondello, Centro Storico |
| Trapani | San Vito Lo Capo, Favignana, Marsala |
| Siracusa | Ortigia, Noto, Marzamemi |
| Ragusa | Modica, Ragusa Ibla, Marina di Ragusa |
| Catania | Centro Storico, Riviera dei Ciclopi |
| Agrigento | Scala dei Turchi, Valle dei Templi |

---

## 🏛️ Analisi Macro - Province

### Metriche Calcolate per Provincia
- **Numero Annunci:** Totale listing attivi
- **Prezzo Medio:** Media prezzi notte
- **ROI Medio:** Stima rendimento medio
- **Saturazione:** Indice competitività mercato
- **% Superhost:** Qualità media host
- **Concentrazione Host:** Multi-property vs single host

### Interpretazione KPI

| KPI Alto | Significato |
|----------|-------------|
| ROI Alto | Mercato redditizio |
| Saturazione Alta | Mercato maturo/competitivo |
| % Superhost Alta | Standard qualità elevato |
| Concentrazione Alta | Dominato da professionisti |

| KPI Basso | Significato |
|-----------|-------------|
| ROI Basso | Margini ridotti |
| Saturazione Bassa | Opportunità entry |
| % Superhost Bassa | Spazio per differenziazione |
| Concentrazione Bassa | Mercato frammentato |

---

## 🏖️ Analisi Micro - Località Turistiche

### Criteri di Selezione Località
- Rilevanza turistica consolidata
- Volume significativo di annunci
- Potenziale di crescita
- Accessibilità e infrastrutture

### Tipologie di Destinazione
1. **Balneari:** San Vito Lo Capo, Cefalù, Mondello
2. **Culturali:** Taormina, Noto, Ortigia
3. **Naturalistiche:** Isole Eolie, Favignana
4. **Enogastronomiche:** Modica, Marsala

---

## 🏠 Analisi per Tipologia (Room Type)

### Categorie Analizzate
| Room Type | Descrizione |
|-----------|-------------|
| **Entire home/apt** | Alloggio completo |
| **Private room** | Stanza privata in alloggio condiviso |
| **Shared room** | Stanza condivisa |
| **Hotel room** | Camera d'albergo |

### Considerazioni per Investimento
- **Entire home/apt:** Maggior ROI, maggior investimento iniziale
- **Private room:** Entry-level, ROI moderato
- **Hotel room:** Richiede licenze specifiche

---

## 📈 Lista Completa 40 Grafici

### PARTE A: Grafici Province (1-10)
| # | Grafico | Tipo |
|---|---------|------|
| 1 | ROI Medio per Provincia | Bar Chart |
| 2 | Prezzo Medio per Provincia | Bar Chart |
| 3 | Numero Annunci per Provincia | Bar Chart |
| 4 | Saturazione per Provincia | Bar Chart |
| 5 | % Superhost per Provincia | Bar Chart |
| 6 | Recensioni Medie per Provincia | Bar Chart |
| 7 | Top 5 Province per ROI | Bar Chart Orizzontale |
| 8 | Top 5 Province più Economiche | Bar Chart Orizzontale |
| 9 | Score Opportunità per Provincia | Bar Chart |
| 10 | Host Concentration per Provincia | Bar Chart |

### PARTE B: Grafici Località Turistiche (11-20)
| # | Grafico | Tipo |
|---|---------|------|
| 11 | ROI Medio Top 15 Località | Bar Chart Orizzontale |
| 12 | Prezzo Medio Top 15 Località | Bar Chart Orizzontale |
| 13 | Saturazione Top 15 Località | Bar Chart Orizzontale |
| 14 | % Superhost Top 15 Località | Bar Chart Orizzontale |
| 15 | Numero Annunci Top 15 Località | Bar Chart Orizzontale |
| 16 | Prezzo per Persona Top 15 Località | Bar Chart Orizzontale |
| 17 | Recensioni Medie Top 15 Località | Bar Chart Orizzontale |
| 18 | Score Opportunità Località | Bar Chart Orizzontale |
| 19 | Top 5 Località Economiche | Bar Chart |
| 20 | Confronto Top 5 Località per ROI | Bar Chart |

### PARTE C: Grafici Tipologie e Room Type (21-28)
| # | Grafico | Tipo |
|---|---------|------|
| 21 | Distribuzione per Room Type | Pie Chart |
| 22 | Prezzo Medio per Room Type | Bar Chart |
| 23 | ROI Stimato per Room Type | Bar Chart |
| 24 | Recensioni Medie per Room Type | Bar Chart |
| 25 | Room Type per Provincia (Stacked) | Stacked Bar |
| 26 | Composizione % Room Type per Provincia | Stacked Bar % |
| 27 | Distribuzione Prezzi per Room Type | Boxplot |
| 28 | Distribuzione ROI per Room Type | Violin Plot |

### PARTE D: Grafici Avanzati - Temporali, Geografici, Correlazioni (29-40)
| # | Grafico | Tipo |
|---|---------|------|
| 29 | Trend Recensioni nel Tempo | Line Chart |
| 30 | Stagionalità Mensile delle Recensioni | Bar Chart |
| 31 | Distribuzione Geografica per Prezzo | Scatter Map |
| 32 | Distribuzione Geografica per ROI | Scatter Map |
| 33 | Disponibilità Media per Provincia | Bar Chart Orizzontale |
| 34 | Notti Minime Richieste per Provincia | Bar Chart Orizzontale |
| 35 | Top 15 Host per Numero Annunci | Bar Chart Orizzontale |
| 36 | Distribuzione Annunci per Host | Histogram |
| 37 | Matrice di Correlazione | Heatmap |
| 38 | Relazione Prezzo vs ROI per Room Type | Scatter Plot |
| 39 | Confronto Multi-KPI per Provincia | Grouped Bar |
| 40 | TOP 10 Zone per Investimento | Bar Chart Orizzontale |

---

## 💡 Raccomandazioni Strategiche

### Per Nuovi Investitori (Entry-Level)
1. **Focus su:** Province con bassa saturazione e ROI medio-alto
2. **Tipologia consigliata:** Entire home/apt in zone emergenti
3. **Budget:** Valutare località secondarie con potenziale di crescita

### Per Investitori Esperti (Scaling)
1. **Focus su:** Località premium con ROI alto
2. **Strategia:** Multi-property nelle zone a maggior rendimento
3. **Differenziazione:** Puntare su qualità per ottenere status Superhost

### Zone da Monitorare
- **Alta Opportunità:** Zone con Score alto (bassa competizione + buon ROI)
- **Da Evitare:** Zone ipersature con ROI decrescente

### Fattori di Rischio
- Stagionalità (concentrazione estate)
- Regolamentazioni locali
- Competizione crescente
- Dipendenza da turismo

---

## 📝 Conclusioni

L'analisi evidenzia significative differenze tra le province siciliane in termini di opportunità di investimento. I fattori chiave da considerare sono:

1. **ROI vs Saturazione:** Bilanciare rendimento atteso con livello di competizione
2. **Tipologia:** L'intera proprietà offre margini migliori ma richiede maggior capitale
3. **Localizzazione:** Le località turistiche consolidate offrono stabilità, quelle emergenti potenziale di crescita
4. **Stagionalità:** Considerare strategie per mitigare la concentrazione estiva

### Next Steps Consigliati
- [ ] Approfondire analisi sulle zone ad alta opportunità identificate
- [ ] Valutare costi di acquisizione/ristrutturazione nelle zone target
- [ ] Analizzare regolamentazioni locali per affitti brevi
- [ ] Definire strategia di pricing dinamica basata su stagionalità

---

## 📁 File Generati

| File | Contenuto |
|------|-----------|
| `analisi_investimenti_sicilia.ipynb` | Notebook completo con analisi e grafici |
| `kpi_province.xlsx` / `.csv` | KPI aggregati per provincia |
| `kpi_localita.xlsx` / `.csv` | KPI aggregati per località turistica |
| `ranking_investimento.xlsx` / `.csv` | Classifica zone per opportunità |
| `REPORT_ANALISI_INVESTIMENTI_SICILIA.md` | Questo report |

---

*Report generato automaticamente dall'analisi Jupyter Notebook*  
*© 2025 - Analisi Investimenti Airbnb Sicilia*
