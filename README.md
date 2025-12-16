# TP2 - Pipeline d'acquisition et transformation de données

## Description

Pipeline de données complet pour l'acquisition, l'enrichissement et la transformation de données Open Data.

**APIs utilisées :**
- **OpenFoodFacts** : Produits alimentaires (API principale)
- **API Adresse** : Géocodage des magasins (enrichissement)

## Installation

```bash
cd tp2-pipeline
uv sync
```

## Configuration

Ollama doit être installé et le modèle mistral téléchargé :
```bash
ollama pull mistral
```

## Utilisation

### Exécuter le pipeline complet

```bash
uv run python -m pipeline.main --category chocolats --max-items 100
```

### Options

| Option | Description | Défaut |
|--------|-------------|--------|
| `--category`, `-c` | Catégorie de produits | chocolats |
| `--max-items`, `-m` | Nombre max de produits | 500 |
| `--skip-enrichment`, `-s` | Ignorer le géocodage | False |
| `--verbose`, `-v` | Afficher la progression | True |

### Exemples

```bash
# Pipeline rapide (sans enrichissement)
uv run python -m pipeline.main -c biscuits -m 50 -s

# Pipeline complet
uv run python -m pipeline.main -c chocolats -m 200
```

## Tests

```bash
uv run pytest tests/ -v
```

## Structure du projet

```
tp2-pipeline/
├── pipeline/
│   ├── __init__.py
│   ├── config.py           # Configuration centralisée
│   ├── models.py           # Modèles Pydantic
│   ├── fetchers/
│   │   ├── base.py         # Classe abstraite
│   │   ├── openfoodfacts.py
│   │   └── adresse.py
│   ├── enricher.py         # Enrichissement croisé
│   ├── transformer.py      # Nettoyage et validation
│   ├── quality.py          # Scoring et rapport
│   ├── storage.py          # Stockage Parquet
│   └── main.py             # Orchestration
├── tests/
│   ├── test_fetchers.py
│   └── test_transformer.py
├── data/
│   ├── raw/                # Données brutes JSON
│   ├── processed/          # Données Parquet
│   └── reports/            # Rapports de qualité
└── README.md
```

## Livrables

- ✅ Pipeline modulaire avec config centralisée
- ✅ Acquisition multi-sources (OpenFoodFacts + API Adresse)
- ✅ Enrichissement par géocodage
- ✅ Transformation et nettoyage des données
- ✅ Scoring de qualité automatique
- ✅ Rapport de qualité Markdown
- ✅ Tests unitaires (pytest)
- ✅ Stockage Parquet

## Auteur

[Votre nom]
