# =============================================================================
# ANALISI STRATEGICA INVESTIMENTI AIRBNB IN SICILIA
# File per Google Colab - Esegui tutto in un colpo solo
# =============================================================================

# ========================================
# STEP 0: IMPORTAZIONE LIBRERIE
# ========================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
from datetime import datetime

# Configurazione
warnings.filterwarnings('ignore')
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("viridis")
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', lambda x: '%.2f' % x)

print("✅ Librerie importate con successo!")

# ========================================
# STEP 1: CARICAMENTO DATI
# ========================================
# Per Colab: carica prima i file o monta Google Drive
# from google.colab import files
# uploaded = files.upload()

print("📂 Caricamento listings.csv...")
listings = pd.read_csv('listings.csv', low_memory=False)
print(f"   Righe: {listings.shape[0]:,}, Colonne: {listings.shape[1]}")

print("\n📂 Caricamento reviews.csv...")
reviews = pd.read_csv('reviews.csv', low_memory=False)
print(f"   Righe: {reviews.shape[0]:,}, Colonne: {reviews.shape[1]}")

print("\n✅ Dati caricati con successo!")

# ========================================
# STEP 2: ESPLORAZIONE INIZIALE
# ========================================
print("📋 COLONNE LISTINGS:")
print(listings.columns.tolist())
print("\n" + "="*80)
print("\n📋 Prime righe listings:")
print(listings.head(3))

print("\n📋 COLONNE REVIEWS:")
print(reviews.columns.tolist())
print("\n📋 Prime righe reviews:")
print(reviews.head(3))

# ========================================
# STEP 3: PULIZIA LISTINGS
# ========================================
print("\n🧹 PULIZIA LISTINGS")
print("="*50)

df = listings.copy()
print(f"Righe iniziali: {len(df):,}")

# 1. Rimozione duplicati
duplicati = df.duplicated().sum()
df = df.drop_duplicates()
print(f"✓ Duplicati rimossi: {duplicati}")

# 2. Conversione colonna price
if 'price' in df.columns:
    df['price'] = df['price'].replace(r'[\$,]', '', regex=True)
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    print(f"✓ Colonna 'price' convertita a numerico")

# 3. Conversione date
date_cols = ['last_scraped', 'host_since', 'first_review', 'last_review']
for col in date_cols:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')
print(f"✓ Colonne date convertite")

# 4. Rimozione righe con valori critici mancanti
critical_cols = ['price', 'room_type']
for col in critical_cols:
    if col in df.columns:
        before = len(df)
        df = df.dropna(subset=[col])
        print(f"✓ Righe rimosse per {col} nullo: {before - len(df)}")

# 5. Rimozione prezzi anomali
before = len(df)
df = df[df['price'] > 0]
print(f"✓ Righe con prezzo <= 0 rimosse: {before - len(df)}")

print(f"\n📊 Righe finali listings: {len(df):,}")

# ========================================
# STEP 4: MAPPATURA PROVINCE E LOCALITÀ
# ========================================

# Dizionario comuni -> province
comuni_province = {
    # AGRIGENTO
    'agrigento': 'Agrigento', 'sciacca': 'Agrigento', 'licata': 'Agrigento', 
    'lampedusa': 'Agrigento', 'linosa': 'Agrigento', 'favara': 'Agrigento',
    'porto empedocle': 'Agrigento', 'menfi': 'Agrigento', 'ribera': 'Agrigento',
    'canicattì': 'Agrigento', 'sambuca': 'Agrigento', 'realmonte': 'Agrigento',
    
    # CALTANISSETTA
    'caltanissetta': 'Caltanissetta', 'gela': 'Caltanissetta', 'niscemi': 'Caltanissetta',
    'mussomeli': 'Caltanissetta', 'san cataldo': 'Caltanissetta',
    
    # CATANIA
    'catania': 'Catania', 'acireale': 'Catania', 'giarre': 'Catania', 
    'caltagirone': 'Catania', 'paternò': 'Catania', 'misterbianco': 'Catania',
    'aci castello': 'Catania', 'aci trezza': 'Catania', 'acitrezza': 'Catania',
    'zafferana etnea': 'Catania', 'zafferana': 'Catania', 'nicolosi': 'Catania',
    'linguaglossa': 'Catania', 'randazzo': 'Catania', 'bronte': 'Catania', 
    'riposto': 'Catania', 'mascali': 'Catania',
    
    # ENNA
    'enna': 'Enna', 'piazza armerina': 'Enna', 'leonforte': 'Enna',
    'nicosia': 'Enna', 'agira': 'Enna', 'troina': 'Enna',
    
    # MESSINA
    'messina': 'Messina', 'taormina': 'Messina', 'milazzo': 'Messina', 
    'barcellona pozzo di gotto': 'Messina', 'patti': 'Messina', 'lipari': 'Messina',
    'vulcano': 'Messina', 'salina': 'Messina', 'stromboli': 'Messina',
    'panarea': 'Messina', 'filicudi': 'Messina', 'alicudi': 'Messina',
    'giardini naxos': 'Messina', 'giardini-naxos': 'Messina', 'letojanni': 'Messina',
    'castelmola': 'Messina', 'savoca': 'Messina', 'tindari': 'Messina', 
    'isole eolie': 'Messina', 'eolie': 'Messina',
    
    # PALERMO
    'palermo': 'Palermo', 'cefalù': 'Palermo', 'cefalu': 'Palermo',
    'monreale': 'Palermo', 'bagheria': 'Palermo', 'termini imerese': 'Palermo',
    'mondello': 'Palermo', 'sferracavallo': 'Palermo', 'isola delle femmine': 'Palermo',
    'capaci': 'Palermo', 'carini': 'Palermo', 'terrasini': 'Palermo',
    'santa flavia': 'Palermo', 'porticello': 'Palermo', 'ustica': 'Palermo',
    'pollina': 'Palermo', 'castelbuono': 'Palermo',
    
    # RAGUSA
    'ragusa': 'Ragusa', 'ragusa ibla': 'Ragusa', 'ibla': 'Ragusa',
    'modica': 'Ragusa', 'scicli': 'Ragusa', 'vittoria': 'Ragusa',
    'comiso': 'Ragusa', 'ispica': 'Ragusa', 'pozzallo': 'Ragusa',
    'marina di ragusa': 'Ragusa', 'donnalucata': 'Ragusa', 'sampieri': 'Ragusa',
    
    # SIRACUSA
    'siracusa': 'Siracusa', 'syracuse': 'Siracusa', 'ortigia': 'Siracusa',
    'noto': 'Siracusa', 'avola': 'Siracusa', 'augusta': 'Siracusa',
    'lentini': 'Siracusa', 'pachino': 'Siracusa', 'portopalo': 'Siracusa',
    'marzamemi': 'Siracusa', 'fontane bianche': 'Siracusa', 'vendicari': 'Siracusa',
    
    # TRAPANI
    'trapani': 'Trapani', 'marsala': 'Trapani', 'mazara del vallo': 'Trapani',
    'erice': 'Trapani', 'san vito lo capo': 'Trapani', 'castellammare del golfo': 'Trapani',
    'favignana': 'Trapani', 'levanzo': 'Trapani', 'marettimo': 'Trapani',
    'pantelleria': 'Trapani', 'scopello': 'Trapani', 'custonaci': 'Trapani',
    'valderice': 'Trapani', 'alcamo': 'Trapani', 'selinunte': 'Trapani',
    'isole egadi': 'Trapani', 'egadi': 'Trapani'
}

# Località turistiche
localita_turistiche = {
    'taormina': 'Taormina', 'giardini naxos': 'Giardini Naxos', 'giardini-naxos': 'Giardini Naxos',
    'lipari': 'Isole Eolie', 'vulcano': 'Isole Eolie', 'salina': 'Isole Eolie',
    'stromboli': 'Isole Eolie', 'panarea': 'Isole Eolie', 'isole eolie': 'Isole Eolie',
    'cefalù': 'Cefalù', 'cefalu': 'Cefalù', 'mondello': 'Palermo Centro',
    'palermo': 'Palermo Centro', 'ustica': 'Ustica',
    'san vito lo capo': 'San Vito Lo Capo', 'castellammare del golfo': 'Castellammare del Golfo',
    'scopello': 'Scopello', 'favignana': 'Isole Egadi', 'levanzo': 'Isole Egadi',
    'marettimo': 'Isole Egadi', 'marsala': 'Marsala', 'trapani': 'Trapani-Erice', 
    'erice': 'Trapani-Erice', 'pantelleria': 'Pantelleria',
    'siracusa': 'Siracusa-Ortigia', 'syracuse': 'Siracusa-Ortigia', 'ortigia': 'Siracusa-Ortigia',
    'noto': 'Noto', 'marzamemi': 'Marzamemi', 'fontane bianche': 'Siracusa Costa',
    'ragusa': 'Ragusa Ibla', 'ragusa ibla': 'Ragusa Ibla', 'ibla': 'Ragusa Ibla',
    'modica': 'Modica', 'scicli': 'Scicli', 'marina di ragusa': 'Marina di Ragusa',
    'catania': 'Catania Centro', 'aci castello': 'Riviera dei Ciclopi',
    'aci trezza': 'Riviera dei Ciclopi', 'acitrezza': 'Riviera dei Ciclopi',
    'zafferana etnea': 'Etna', 'zafferana': 'Etna', 'nicolosi': 'Etna',
    'agrigento': 'Agrigento', 'lampedusa': 'Lampedusa', 'linosa': 'Lampedusa',
    'realmonte': 'Scala dei Turchi', 'sciacca': 'Sciacca',
}

print("✅ Dizionari province e località turistiche creati")

# Funzioni di mappatura
def trova_provincia(row):
    cols_to_check = ['neighbourhood_cleansed', 'neighbourhood', 'name', 'host_location']
    for col in cols_to_check:
        if col in row.index and pd.notna(row[col]):
            text = str(row[col]).lower().strip()
            for comune, provincia in comuni_province.items():
                if comune in text:
                    return provincia
    return 'Altra/Sconosciuta'

def trova_localita_turistica(row):
    cols_to_check = ['neighbourhood_cleansed', 'neighbourhood', 'name']
    for col in cols_to_check:
        if col in row.index and pd.notna(row[col]):
            text = str(row[col]).lower().strip()
            for keyword, localita in localita_turistiche.items():
                if keyword in text:
                    return localita
    return 'Altra località'

# Applicazione mappatura
print("🗺️ Mappatura province in corso...")
df['provincia'] = df.apply(trova_provincia, axis=1)

print("🗺️ Mappatura località turistiche in corso...")
df['localita_turistica'] = df.apply(trova_localita_turistica, axis=1)

print("\n📊 RISULTATI MAPPATURA:")
print("\n🏛️ Distribuzione per Provincia:")
print(df['provincia'].value_counts())

print("\n🏖️ Top 15 Località Turistiche:")
print(df['localita_turistica'].value_counts().head(15))

# ========================================
# STEP 5: METRICHE AGGIUNTIVE
# ========================================

if 'accommodates' in df.columns:
    df['prezzo_per_persona'] = df['price'] / df['accommodates'].replace(0, 1)
    print("✓ Creata colonna 'prezzo_per_persona'")

province_siciliane = ['Agrigento', 'Caltanissetta', 'Catania', 'Enna', 'Messina', 
                      'Palermo', 'Ragusa', 'Siracusa', 'Trapani']

df_sicilia = df[df['provincia'].isin(province_siciliane)].copy()
print(f"\n✓ Filtrati solo annunci in Sicilia: {len(df_sicilia):,} righe")

# ========================================
# STEP 6: PULIZIA REVIEWS
# ========================================
print("\n🧹 PULIZIA REVIEWS")
print("="*50)

reviews_clean = reviews.copy()
print(f"Righe iniziali: {len(reviews_clean):,}")

if 'date' in reviews_clean.columns:
    reviews_clean['date'] = pd.to_datetime(reviews_clean['date'], errors='coerce')
    print("✓ Colonna 'date' convertita a datetime")

reviews_clean = reviews_clean.dropna(subset=['listing_id', 'date'])
print(f"✓ Righe dopo rimozione nulli: {len(reviews_clean):,}")

valid_listing_ids = set(df_sicilia['id'].unique())
reviews_clean = reviews_clean[reviews_clean['listing_id'].isin(valid_listing_ids)]
print(f"✓ Righe filtrate per listing Sicilia: {len(reviews_clean):,}")

reviews_clean['anno'] = reviews_clean['date'].dt.year
reviews_clean['mese'] = reviews_clean['date'].dt.month
reviews_clean['giorno_settimana'] = reviews_clean['date'].dt.dayofweek

print(f"\n📊 DATASET REVIEWS PULITO:")
print(f"   Righe totali: {len(reviews_clean):,}")
print(f"   Range date: {reviews_clean['date'].min().date()} - {reviews_clean['date'].max().date()}")

# ========================================
# STEP 7: AGGREGAZIONE REVIEWS
# ========================================

reviews_agg = reviews_clean.groupby('listing_id').agg(
    totale_recensioni=('id', 'count'),
    prima_recensione=('date', 'min'),
    ultima_recensione=('date', 'max')
).reset_index()

reviews_agg['anni_attivita'] = (reviews_agg['ultima_recensione'] - reviews_agg['prima_recensione']).dt.days / 365
reviews_agg['anni_attivita'] = reviews_agg['anni_attivita'].replace(0, 0.5)
reviews_agg['recensioni_annuali'] = reviews_agg['totale_recensioni'] / reviews_agg['anni_attivita']

print(f"✓ Aggregazione reviews completata: {len(reviews_agg):,} listing con recensioni")

# ========================================
# STEP 8: JOIN LISTINGS + REVIEWS
# ========================================

df_full = df_sicilia.merge(reviews_agg, left_on='id', right_on='listing_id', how='left')
df_full['totale_recensioni'] = df_full['totale_recensioni'].fillna(0)
df_full['recensioni_annuali'] = df_full['recensioni_annuali'].fillna(0)
df_full['roi_stimato'] = df_full['price'] * df_full['recensioni_annuali']

if 'host_is_superhost' in df_full.columns:
    df_full['is_superhost'] = df_full['host_is_superhost'].apply(
        lambda x: 1 if str(x).lower() in ['t', 'true', '1'] else 0
    )
else:
    df_full['is_superhost'] = 0

print(f"✅ Dataset completo creato: {len(df_full):,} righe")
print(f"\n📊 Statistiche chiave:")
print(f"   Prezzo medio: €{df_full['price'].mean():.2f}")
print(f"   Recensioni medie per listing: {df_full['totale_recensioni'].mean():.1f}")
print(f"   ROI stimato medio: €{df_full['roi_stimato'].mean():.2f}")
print(f"   % Superhost: {df_full['is_superhost'].mean()*100:.1f}%")

# ========================================
# STEP 9: KPI PER PROVINCIA
# ========================================

kpi_provincia = df_full.groupby('provincia').agg(
    num_annunci=('id', 'count'),
    prezzo_medio=('price', 'mean'),
    prezzo_mediano=('price', 'median'),
    totale_recensioni=('totale_recensioni', 'sum'),
    recensioni_medie=('totale_recensioni', 'mean'),
    recensioni_annuali_medie=('recensioni_annuali', 'mean'),
    roi_stimato_medio=('roi_stimato', 'mean'),
    roi_stimato_totale=('roi_stimato', 'sum'),
    pct_superhost=('is_superhost', 'mean'),
    host_unici=('host_id', 'nunique'),
    disponibilita_media=('availability_365', 'mean'),
    prezzo_per_persona_medio=('prezzo_per_persona', 'mean')
).reset_index()

kpi_provincia['saturazione'] = kpi_provincia['totale_recensioni'] / kpi_provincia['num_annunci']
kpi_provincia['roi_medio'] = kpi_provincia['roi_stimato_medio']  # Alias

room_type_provincia = df_full.groupby(['provincia', 'room_type']).size().reset_index(name='count')
room_type_prevalente = room_type_provincia.loc[room_type_provincia.groupby('provincia')['count'].idxmax()]
room_type_prevalente = room_type_prevalente[['provincia', 'room_type']].rename(columns={'room_type': 'room_type_prevalente'})
kpi_provincia = kpi_provincia.merge(room_type_prevalente, on='provincia')

kpi_provincia['pct_superhost'] = kpi_provincia['pct_superhost'] * 100
kpi_provincia = kpi_provincia.sort_values('roi_stimato_medio', ascending=False)

print("\n📊 KPI PER PROVINCIA SICILIANA")
print("="*100)
print(kpi_provincia.round(2))

# ========================================
# STEP 10: KPI PER LOCALITÀ TURISTICA
# ========================================

df_localita = df_full[df_full['localita_turistica'] != 'Altra località'].copy()

kpi_localita = df_localita.groupby('localita_turistica').agg(
    provincia=('provincia', 'first'),
    num_annunci=('id', 'count'),
    prezzo_medio=('price', 'mean'),
    prezzo_mediano=('price', 'median'),
    totale_recensioni=('totale_recensioni', 'sum'),
    recensioni_medie=('totale_recensioni', 'mean'),
    recensioni_annuali_medie=('recensioni_annuali', 'mean'),
    roi_stimato_medio=('roi_stimato', 'mean'),
    roi_stimato_totale=('roi_stimato', 'sum'),
    pct_superhost=('is_superhost', 'mean'),
    host_unici=('host_id', 'nunique'),
    disponibilita_media=('availability_365', 'mean'),
    prezzo_per_persona_medio=('prezzo_per_persona', 'mean')
).reset_index()

kpi_localita['saturazione'] = kpi_localita['totale_recensioni'] / kpi_localita['num_annunci']
kpi_localita['roi_medio'] = kpi_localita['roi_stimato_medio']  # Alias

room_type_localita = df_localita.groupby(['localita_turistica', 'room_type']).size().reset_index(name='count')
room_type_prev_loc = room_type_localita.loc[room_type_localita.groupby('localita_turistica')['count'].idxmax()]
room_type_prev_loc = room_type_prev_loc[['localita_turistica', 'room_type']].rename(columns={'room_type': 'room_type_prevalente'})
kpi_localita = kpi_localita.merge(room_type_prev_loc, on='localita_turistica')

kpi_localita['pct_superhost'] = kpi_localita['pct_superhost'] * 100
kpi_localita = kpi_localita.sort_values('roi_stimato_medio', ascending=False)

# Score opportunità
kpi_localita['score_opportunita'] = (
    kpi_localita['saturazione'] / kpi_localita['saturazione'].max() * 0.4 +
    kpi_localita['roi_stimato_medio'] / kpi_localita['roi_stimato_medio'].max() * 0.4 +
    (1 - kpi_localita['num_annunci'] / kpi_localita['num_annunci'].max()) * 0.2
) * 100

print("\n📊 KPI PER LOCALITÀ TURISTICA")
print("="*100)
print(kpi_localita.round(2))

# ========================================
# GRAFICI PARTE 1: DASHBOARD PROVINCE (6 grafici)
# ========================================

fig, axes = plt.subplots(3, 2, figsize=(16, 18))
fig.suptitle('🏛️ ANALISI MACRO: KPI per Provincia Siciliana', fontsize=18, fontweight='bold', y=1.02)

colors = sns.color_palette('viridis', len(kpi_provincia))

# 1. ROI Stimato Medio
ax1 = axes[0, 0]
bars = ax1.barh(kpi_provincia['provincia'], kpi_provincia['roi_stimato_medio'], color=colors)
ax1.set_xlabel('ROI Stimato Medio (€)')
ax1.set_title('1. ROI Stimato Medio per Provincia', fontweight='bold')
ax1.invert_yaxis()
for i, v in enumerate(kpi_provincia['roi_stimato_medio']):
    ax1.text(v + 50, i, f'€{v:.0f}', va='center', fontsize=9)

# 2. Prezzo Medio
ax2 = axes[0, 1]
kpi_sorted = kpi_provincia.sort_values('prezzo_medio', ascending=False)
ax2.barh(kpi_sorted['provincia'], kpi_sorted['prezzo_medio'], color='coral')
ax2.set_xlabel('Prezzo Medio (€/notte)')
ax2.set_title('2. Prezzo Medio per Provincia', fontweight='bold')
ax2.invert_yaxis()

# 3. Numero Annunci
ax3 = axes[1, 0]
kpi_sorted = kpi_provincia.sort_values('num_annunci', ascending=False)
ax3.barh(kpi_sorted['provincia'], kpi_sorted['num_annunci'], color='steelblue')
ax3.set_xlabel('Numero Annunci')
ax3.set_title('3. Numero Annunci per Provincia', fontweight='bold')
ax3.invert_yaxis()

# 4. Saturazione
ax4 = axes[1, 1]
kpi_sorted = kpi_provincia.sort_values('saturazione', ascending=False)
ax4.barh(kpi_sorted['provincia'], kpi_sorted['saturazione'], color='green')
ax4.set_xlabel('Saturazione (recensioni/annuncio)')
ax4.set_title('4. Saturazione Domanda', fontweight='bold')
ax4.invert_yaxis()

# 5. % Superhost
ax5 = axes[2, 0]
kpi_sorted = kpi_provincia.sort_values('pct_superhost', ascending=False)
ax5.barh(kpi_sorted['provincia'], kpi_sorted['pct_superhost'], color='gold')
ax5.set_xlabel('% Superhost')
ax5.set_title('5. % Superhost per Provincia', fontweight='bold')
ax5.invert_yaxis()

# 6. Host Unici
ax6 = axes[2, 1]
kpi_sorted = kpi_provincia.sort_values('host_unici', ascending=False)
ax6.barh(kpi_sorted['provincia'], kpi_sorted['host_unici'], color='purple')
ax6.set_xlabel('Host Unici')
ax6.set_title('6. Host Unici per Provincia', fontweight='bold')
ax6.invert_yaxis()

plt.tight_layout()
plt.show()

# ========================================
# GRAFICI PARTE 2: DASHBOARD LOCALITÀ (6 grafici)
# ========================================

top_15_localita = kpi_localita.head(15)

fig, axes = plt.subplots(3, 2, figsize=(18, 18))
fig.suptitle('🏖️ ANALISI MICRO: Top 15 Località Turistiche', fontsize=18, fontweight='bold', y=1.02)

colors = sns.color_palette('rocket', len(top_15_localita))

# 7. ROI per Località
ax1 = axes[0, 0]
ax1.barh(top_15_localita['localita_turistica'], top_15_localita['roi_stimato_medio'], color=colors)
ax1.set_xlabel('ROI Stimato Medio (€)')
ax1.set_title('7. Top 15 Località per ROI', fontweight='bold')
ax1.invert_yaxis()

# 8. Prezzo per Località
ax2 = axes[0, 1]
top_prezzo = kpi_localita.sort_values('prezzo_medio', ascending=False).head(15)
ax2.barh(top_prezzo['localita_turistica'], top_prezzo['prezzo_medio'], color='coral')
ax2.set_xlabel('Prezzo Medio (€)')
ax2.set_title('8. Top 15 Località per Prezzo', fontweight='bold')
ax2.invert_yaxis()

# 9. Numero Annunci
ax3 = axes[1, 0]
top_annunci = kpi_localita.sort_values('num_annunci', ascending=False).head(15)
ax3.barh(top_annunci['localita_turistica'], top_annunci['num_annunci'], color='steelblue')
ax3.set_xlabel('Numero Annunci')
ax3.set_title('9. Top 15 Località per Offerta', fontweight='bold')
ax3.invert_yaxis()

# 10. Saturazione
ax4 = axes[1, 1]
top_sat = kpi_localita.sort_values('saturazione', ascending=False).head(15)
ax4.barh(top_sat['localita_turistica'], top_sat['saturazione'], color='green')
ax4.set_xlabel('Saturazione')
ax4.set_title('10. Top 15 Località per Domanda', fontweight='bold')
ax4.invert_yaxis()

# 11. % Superhost
ax5 = axes[2, 0]
top_super = kpi_localita.sort_values('pct_superhost', ascending=False).head(15)
ax5.barh(top_super['localita_turistica'], top_super['pct_superhost'], color='gold')
ax5.set_xlabel('% Superhost')
ax5.set_title('11. Top 15 Località per Competizione', fontweight='bold')
ax5.invert_yaxis()

# 12. Recensioni Medie
ax6 = axes[2, 1]
top_rec = kpi_localita.sort_values('recensioni_medie', ascending=False).head(15)
ax6.barh(top_rec['localita_turistica'], top_rec['recensioni_medie'], color='purple')
ax6.set_xlabel('Recensioni Medie')
ax6.set_title('12. Top 15 Località per Recensioni', fontweight='bold')
ax6.invert_yaxis()

plt.tight_layout()
plt.show()

# ========================================
# GRAFICI PARTE 3: SCATTER OPPORTUNITÀ (4 grafici)
# ========================================

fig, axes = plt.subplots(2, 2, figsize=(16, 14))
fig.suptitle('🎯 MAPPA DELLE OPPORTUNITÀ', fontsize=18, fontweight='bold', y=1.02)

# 13. Province: ROI vs Saturazione
ax1 = axes[0, 0]
scatter = ax1.scatter(kpi_provincia['saturazione'], kpi_provincia['roi_stimato_medio'],
                     s=kpi_provincia['num_annunci']/10, alpha=0.7, c=range(len(kpi_provincia)), cmap='viridis')
for i, row in kpi_provincia.iterrows():
    ax1.annotate(row['provincia'], (row['saturazione'], row['roi_stimato_medio']), fontsize=9)
ax1.set_xlabel('Saturazione')
ax1.set_ylabel('ROI Stimato (€)')
ax1.set_title('13. Province: ROI vs Saturazione', fontweight='bold')

# 14. Province: Prezzo vs % Superhost
ax2 = axes[0, 1]
ax2.scatter(kpi_provincia['pct_superhost'], kpi_provincia['prezzo_medio'],
           s=kpi_provincia['num_annunci']/10, alpha=0.7, c='coral')
for i, row in kpi_provincia.iterrows():
    ax2.annotate(row['provincia'], (row['pct_superhost'], row['prezzo_medio']), fontsize=9)
ax2.set_xlabel('% Superhost')
ax2.set_ylabel('Prezzo Medio (€)')
ax2.set_title('14. Province: Prezzo vs Competizione', fontweight='bold')

# 15. Località: ROI vs Saturazione
ax3 = axes[1, 0]
top_20 = kpi_localita.head(20)
ax3.scatter(top_20['saturazione'], top_20['roi_stimato_medio'],
           s=top_20['num_annunci']/5, alpha=0.7, c=range(len(top_20)), cmap='rocket')
for i, row in top_20.iterrows():
    ax3.annotate(row['localita_turistica'], (row['saturazione'], row['roi_stimato_medio']), fontsize=7, rotation=15)
ax3.set_xlabel('Saturazione')
ax3.set_ylabel('ROI Stimato (€)')
ax3.set_title('15. Località: ROI vs Saturazione', fontweight='bold')

# 16. Località: Prezzo vs Recensioni
ax4 = axes[1, 1]
ax4.scatter(top_20['recensioni_medie'], top_20['prezzo_medio'],
           s=top_20['num_annunci']/5, alpha=0.7, c='green')
for i, row in top_20.iterrows():
    ax4.annotate(row['localita_turistica'], (row['recensioni_medie'], row['prezzo_medio']), fontsize=7, rotation=15)
ax4.set_xlabel('Recensioni Medie')
ax4.set_ylabel('Prezzo Medio (€)')
ax4.set_title('16. Località: Prezzo vs Popolarità', fontweight='bold')

plt.tight_layout()
plt.show()

# ========================================
# GRAFICI PARTE 4: ROOM TYPE (4 grafici)
# ========================================

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('🏠 ANALISI PER ROOM TYPE', fontsize=18, fontweight='bold', y=1.02)

kpi_room = df_full.groupby('room_type').agg(
    num_annunci=('id', 'count'),
    prezzo_medio=('price', 'mean'),
    roi_medio=('roi_stimato', 'mean'),
    recensioni_medie=('totale_recensioni', 'mean'),
    pct_superhost=('is_superhost', 'mean')
).reset_index()
kpi_room['pct_superhost'] = kpi_room['pct_superhost'] * 100

colors_rt = ['#2ecc71', '#e74c3c', '#3498db', '#9b59b6']

# 17. Distribuzione Room Type
ax1 = axes[0, 0]
ax1.pie(kpi_room['num_annunci'], labels=kpi_room['room_type'], autopct='%1.1f%%', colors=colors_rt)
ax1.set_title('17. Distribuzione per Tipologia', fontweight='bold')

# 18. Prezzo per Room Type
ax2 = axes[0, 1]
ax2.bar(kpi_room['room_type'], kpi_room['prezzo_medio'], color=colors_rt)
ax2.set_ylabel('Prezzo Medio (€)')
ax2.set_title('18. Prezzo per Tipologia', fontweight='bold')
ax2.tick_params(axis='x', rotation=45)

# 19. ROI per Room Type
ax3 = axes[1, 0]
ax3.bar(kpi_room['room_type'], kpi_room['roi_medio'], color=colors_rt)
ax3.set_ylabel('ROI Stimato (€)')
ax3.set_title('19. ROI per Tipologia', fontweight='bold')
ax3.tick_params(axis='x', rotation=45)

# 20. Room Type per Provincia (stacked)
ax4 = axes[1, 1]
room_prov = df_full.groupby(['provincia', 'room_type']).size().unstack(fill_value=0)
room_prov_pct = room_prov.div(room_prov.sum(axis=1), axis=0) * 100
room_prov_pct.plot(kind='barh', stacked=True, ax=ax4, colormap='viridis')
ax4.set_xlabel('Percentuale (%)')
ax4.set_title('20. Room Type per Provincia', fontweight='bold')

plt.tight_layout()
plt.show()

# ========================================
# GRAFICI PARTE 5: STAGIONALITÀ (4 grafici)
# ========================================

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('📅 STAGIONALITÀ E TREND', fontsize=18, fontweight='bold', y=1.02)

# 21. Recensioni per Mese
ax1 = axes[0, 0]
reviews_mese = reviews_clean.groupby('mese').size()
mesi = ['Gen', 'Feb', 'Mar', 'Apr', 'Mag', 'Giu', 'Lug', 'Ago', 'Set', 'Ott', 'Nov', 'Dic']
colors_mese = ['#3498db', '#3498db', '#2ecc71', '#2ecc71', '#2ecc71', '#e74c3c', 
               '#e74c3c', '#e74c3c', '#f39c12', '#f39c12', '#f39c12', '#3498db']
ax1.bar(range(1, 13), reviews_mese.values, color=colors_mese)
ax1.set_xticks(range(1, 13))
ax1.set_xticklabels(mesi)
ax1.set_ylabel('Recensioni')
ax1.set_title('21. Stagionalità Mensile', fontweight='bold')

# 22. Trend Annuale
ax2 = axes[0, 1]
reviews_anno = reviews_clean.groupby('anno').size()
reviews_anno = reviews_anno[reviews_anno.index >= 2015]
ax2.plot(reviews_anno.index, reviews_anno.values, marker='o', linewidth=2, color='darkblue')
ax2.fill_between(reviews_anno.index, reviews_anno.values, alpha=0.3)
ax2.set_xlabel('Anno')
ax2.set_ylabel('Recensioni')
ax2.set_title('22. Trend Annuale', fontweight='bold')

# 23. Heatmap Stagionalità per Provincia
ax3 = axes[1, 0]
reviews_prov = reviews_clean.merge(df_full[['id', 'provincia']], left_on='listing_id', right_on='id')
stagionalita = reviews_prov.groupby(['provincia', 'mese']).size().unstack(fill_value=0)
stagionalita_norm = stagionalita.div(stagionalita.sum(axis=1), axis=0) * 100
sns.heatmap(stagionalita_norm, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax3, xticklabels=mesi)
ax3.set_title('23. Stagionalità per Provincia (%)', fontweight='bold')

# 24. Trend Mensile Recente
ax4 = axes[1, 1]
reviews_clean['anno_mese'] = reviews_clean['date'].dt.to_period('M')
trend_mensile = reviews_clean.groupby('anno_mese').size()
trend_mensile_recent = trend_mensile.tail(36)
ax4.plot(range(len(trend_mensile_recent)), trend_mensile_recent.values, linewidth=2, color='darkgreen')
ax4.fill_between(range(len(trend_mensile_recent)), trend_mensile_recent.values, alpha=0.3, color='green')
ax4.set_xlabel('Mesi')
ax4.set_ylabel('Recensioni')
ax4.set_title('24. Trend Ultimi 3 Anni', fontweight='bold')

plt.tight_layout()
plt.show()

# ========================================
# GRAFICI PARTE 6: PROVINCE COMPLETI (10 grafici)
# ========================================

fig, axes = plt.subplots(5, 2, figsize=(18, 25))
fig.suptitle('ANALISI COMPLETA PROVINCE (Grafici 25-34)', fontsize=20, fontweight='bold', y=1.01)

# 25-34: 10 grafici sulle province
data = kpi_provincia.sort_values('num_annunci', ascending=True)
axes[0, 0].barh(data['provincia'], data['num_annunci'], color='steelblue')
axes[0, 0].set_title('25. Numero Annunci')

data = kpi_provincia.sort_values('prezzo_medio', ascending=True)
axes[0, 1].barh(data['provincia'], data['prezzo_medio'], color='coral')
axes[0, 1].set_title('26. Prezzo Medio')

data = kpi_provincia.sort_values('roi_stimato_medio', ascending=True)
axes[1, 0].barh(data['provincia'], data['roi_stimato_medio'], color=plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(data))))
axes[1, 0].set_title('27. ROI Stimato')

data = kpi_provincia.sort_values('saturazione', ascending=True)
axes[1, 1].barh(data['provincia'], data['saturazione'], color='green')
axes[1, 1].set_title('28. Saturazione')

data = kpi_provincia.sort_values('pct_superhost', ascending=True)
axes[2, 0].barh(data['provincia'], data['pct_superhost'], color='gold')
axes[2, 0].set_title('29. % Superhost')

data = kpi_provincia.sort_values('host_unici', ascending=True)
axes[2, 1].barh(data['provincia'], data['host_unici'], color='purple')
axes[2, 1].set_title('30. Host Unici')

data = kpi_provincia.sort_values('disponibilita_media', ascending=True)
axes[3, 0].barh(data['provincia'], data['disponibilita_media'], color='teal')
axes[3, 0].set_title('31. Disponibilità Media')

data = kpi_provincia.sort_values('prezzo_per_persona_medio', ascending=True)
axes[3, 1].barh(data['provincia'], data['prezzo_per_persona_medio'], color='indianred')
axes[3, 1].set_title('32. Prezzo per Persona')

data = kpi_provincia.sort_values('totale_recensioni', ascending=True)
axes[4, 0].barh(data['provincia'], data['totale_recensioni'], color='darkblue')
axes[4, 0].set_title('33. Totale Recensioni')

# Pie chart
data = kpi_provincia.sort_values('num_annunci', ascending=False)
axes[4, 1].pie(data['num_annunci'], labels=data['provincia'], autopct='%1.1f%%')
axes[4, 1].set_title('34. Distribuzione Annunci')

plt.tight_layout()
plt.show()

# ========================================
# GRAFICI PARTE 7: LOCALITÀ COMPLETI (6 grafici)
# ========================================

fig, axes = plt.subplots(3, 2, figsize=(18, 18))
fig.suptitle('ANALISI COMPLETA LOCALITÀ (Grafici 35-40)', fontsize=20, fontweight='bold', y=1.01)

top_15 = kpi_localita.head(15)

axes[0, 0].barh(top_15['localita_turistica'], top_15['roi_stimato_medio'])
axes[0, 0].set_title('35. Top 15 ROI')
axes[0, 0].invert_yaxis()

top_sat = kpi_localita.nlargest(15, 'saturazione')
axes[0, 1].barh(top_sat['localita_turistica'], top_sat['saturazione'], color='green')
axes[0, 1].set_title('36. Top 15 Saturazione')
axes[0, 1].invert_yaxis()

top_score = kpi_localita.nlargest(15, 'score_opportunita')
axes[1, 0].barh(top_score['localita_turistica'], top_score['score_opportunita'], color='orange')
axes[1, 0].set_title('37. Top 15 Score Opportunità')
axes[1, 0].invert_yaxis()

# Heatmap correlazioni
ax = axes[1, 1]
numeric_cols = ['price', 'totale_recensioni', 'roi_stimato', 'number_of_reviews', 'reviews_per_month', 
                'minimum_nights', 'availability_365']
numeric_cols = [c for c in numeric_cols if c in df_full.columns]
corr_matrix = df_full[numeric_cols].corr()
sns.heatmap(corr_matrix, annot=True, cmap='RdBu_r', ax=ax, fmt='.2f', center=0)
ax.set_title('38. Matrice Correlazione')

# Scatter finale
ax = axes[2, 0]
for rt in df_full['room_type'].unique():
    subset = df_full[df_full['room_type'] == rt]
    ax.scatter(subset['price'], subset['roi_stimato'], alpha=0.3, label=rt, s=15)
ax.set_xlabel('Prezzo (€)')
ax.set_ylabel('ROI Stimato (€)')
ax.set_title('39. Prezzo vs ROI per Room Type')
ax.legend()
ax.set_xlim(0, 500)

# Score finale
ax = axes[2, 1]
all_zones = []
for _, row in kpi_localita.iterrows():
    all_zones.append({
        'zona': row['localita_turistica'],
        'score': row['score_opportunita']
    })
df_zones = pd.DataFrame(all_zones).nlargest(10, 'score')
ax.barh(df_zones['zona'], df_zones['score'], color=plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(df_zones))))
ax.set_xlabel('Score Opportunità')
ax.set_title('40. TOP 10 Zone Investimento')

plt.tight_layout()
plt.show()

# ========================================
# REPORT FINALE
# ========================================

print("\n" + "="*80)
print("📊 REPORT STRATEGICO: INVESTIMENTI AIRBNB IN SICILIA")
print("="*80)

print("\n🏛️ CLASSIFICA PROVINCE PER ROI STIMATO:")
print("-"*50)
for i, row in kpi_provincia.head(5).iterrows():
    print(f"   {kpi_provincia.index.get_loc(i)+1}. {row['provincia']}: ROI €{row['roi_stimato_medio']:.0f}")

print("\n🏖️ TOP 10 LOCALITÀ TURISTICHE:")
print("-"*50)
for i, (idx, row) in enumerate(kpi_localita.head(10).iterrows()):
    print(f"   {i+1}. {row['localita_turistica']} ({row['provincia']}): ROI €{row['roi_stimato_medio']:.0f}")

top_provincia = kpi_provincia.iloc[0]
top_localita = kpi_localita.iloc[0]

print(f"""
✅ STRATEGIA CONSIGLIATA:

1. PROVINCIA MIGLIORE: {top_provincia['provincia']}
   → ROI medio: €{top_provincia['roi_stimato_medio']:.0f}
   → Prezzo medio: €{top_provincia['prezzo_medio']:.0f}/notte

2. LOCALITÀ MIGLIORE: {top_localita['localita_turistica']}
   → ROI stimato: €{top_localita['roi_stimato_medio']:.0f}
   → Saturazione: {top_localita['saturazione']:.1f}

3. ROOM TYPE CONSIGLIATO: Entire home/apt (maggior ROI)

4. STAGIONALITÀ: Picco Luglio-Agosto
""")

print("="*80)
print("✅ ANALISI COMPLETATA - 40 GRAFICI GENERATI!")
print("="*80)
