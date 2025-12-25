# OAR Traceability Data Pipeline

## Description
Pipeline automatisé pour extraire, nettoyer, analyser et structurer les données de l'Open Apparel Registry (OAR) pour les pays méditerranéens.

## Structure du Projet
```
project/
├── main.py                      # Orchestrateur principal
├── scrape_oar.py               # Extraction des données OAR
├── clean_companies.py          # Nettoyage des entreprises
├── clean_facilities.py         # Traitement des installations
├── relational_builder.py       # Construction relationnelle
├── analytics_dashboards.py     # Génération de graphiques
├── ai_module.py                # Module d'analyse IA
├── export_final.py             # Export final et résumé
├── data/                       # Dossier des données
├── output/                     # Dossier des résultats
└── README.md                   # Ce fichier
```

## Installation

### Prérequis
- Python 3.8+
- pip

### Dépendances
```bash
pip install pandas requests matplotlib
```

## Utilisation

### Exécution Complète
```bash
python main.py
```

### Exécution par Phase
```bash
# Phase 1: Extraction
python scrape_oar.py

# Phase 2: Nettoyage entreprises
python clean_companies.py

# Phase 3: Traitement installations
python clean_facilities.py

# Phase 4: Structure relationnelle
python relational_builder.py

# Phase 5: Analytics
python analytics_dashboards.py

# Phase 6: Analyse IA
python ai_module.py

# Phase 7: Export final
python export_final.py
```

## Données Produites

### Fichiers de Données
- `data/raw_oar_data.csv` - Données brutes OAR
- `data/cleaned_companies.csv` - Entreprises nettoyées
- `data/cleaned_facilities.csv` - Installations nettoyées
- `data/company_facilities.csv` - Liens entreprises-installations

### Résultats d'Analyse
- `output/charts/companies_by_country.png` - Graphique par pays
- `output/charts/facilities_per_company.png` - Distribution des installations
- `output/ai_sustainability_analysis.csv` - Analyse de durabilité

### Export Final
- `output/final/final_companies.csv` - Dataset final entreprises
- `output/final/final_facilities.csv` - Dataset final installations
- `output/final/final_company_facilities.csv` - Liens finaux
- `output/final/pipeline_summary.json` - Statistiques JSON
- `output/final/pipeline_report.txt` - Rapport texte

## Pays Couverts
- Maroc
- Espagne
- Portugal
- Italie
- France
- Grèce
- Malte

## Logs
Les logs d'exécution sont sauvegardés dans `pipeline_YYYYMMDD_HHMMSS.log`

## Notes Techniques
- Tous les IDs sont générés de manière déterministe (MD5)
- Le pipeline gère automatiquement les doublons
- Les relations orphelines sont détectées et nettoyées
- Rate limiting appliqué pour les requêtes API (0.5s entre requêtes)

## Module IA
Détection de mots-clés liés à la durabilité dans les descriptions d'entreprises:
- sustainable, eco, green, organic
- fair trade, ethical, renewable
- recycled, carbon neutral, etc.