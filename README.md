# Used Vehicle Data Mining Project

## Project Overview

This university project performs Data Mining on the **Kaggle `andreinovikov/used-cars-dataset`** (~762,091 Cars.com used-car listings, CC0/Public Domain), adapting all code and notebooks to the new schema and creating a reproducible 50k sample with train/test split for the Data Mining pipeline.

The project explores four Data Mining tasks:
1. **Regression** — Price prediction
2. **Classification** — Price category prediction
3. **Clustering** — Vehicle grouping/segmentation
4. **Association Rules** — Attribute relationships

## Dataset

- **Source:** Cars.com used-vehicle listings (web-scraped by Andrei Novikov)
- **Dataset:** Kaggle `andreinovikov/used-cars-dataset` (762,091 listings, CC0/Public Domain)
- **License:** CC0-1.0 (Public Domain) — no attribution required
- **Records:** 762,091 total (50k sample used for analysis)
- **Target variable:** `price`
- **Primary dataset:** `data/raw/used_cars/used_cars.csv` (50k sample), `data/raw/used_cars/train.csv` (80% split), `data/raw/used_cars/test.csv` (20% split)

**Important:** This dataset represents US Craigslist used-vehicle listings. Do NOT describe it
as Nepal's used-vehicle market. The Hamrobazar scraper experiment remains documented
separately and must NOT be merged into the main dataset.

### License Attribution

This project uses the **Kaggle `andreinovikov/used-cars-dataset`** (762,091 Cars.com used-car listings, CC0/Public Domain).

**License:** CC0-1.0 (Public Domain) — no attribution required, but documented for transparency.

You are free to share and adapt the material, even commercially, under the following terms:

- **Attribution:** Not required by CC0, but the dataset source will be cited: "Andreino
kov / Cars.com used-car dataset, Kaggle, CC0-1.0".
- **License URL:** https://creativecommons.org/publicdomain/zero/1.0/
- **No additional restrictions:** No restrictions; the dataset is in the public domain.

**Suggested citation:**
```
Andreinoikov, A. (2023). "Used Cars Dataset" [Data set]. Kaggle.
https://www.kaggle.com/datasets/andreinovikov/used-cars-dataset
```

## Project Structure

```
data-mining-used-vehicle/
├── data/
│   ├── raw/            # Raw CSV files (train.csv, test.csv)
│   ├── processed/      # Cleaned and final datasets
│   └── metadata/       # Profile and analysis CSVs
├── notebooks/          # Jupyter Notebooks for each phase
│   ├── 01_eda.ipynb
│   ├── 02_regression.ipynb
│   ├── 03_classification.ipynb
│   ├── 04_clustering.ipynb
│   └── 05_association_rules.ipynb
├── src/                # Python source modules
│   ├── data/           # Loading utilities
│   ├── preprocessing/  # Data cleaning pipeline
│   ├── analysis/       # EDA and helper functions
│   ├── regression/     # Regression models
│   ├── classification/ # Classification models
│   ├── clustering/     # Clustering algorithms
│   └── association/    # Association rule mining
├── results/            # Figures, tables, trained models
│   ├── figures/
│   ├── tables/
│   └── models/
├── docs/               # Report and results documentation
│   ├── dataset-audit.md
│   ├── dataset-audit-ground-truth.md
│   ├── dataset-audit-final-report.md
│   └── results.md
├── requirements.txt
└── README.md
```

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Place the dataset:**
   - Put `train.csv` at: `data/raw/used_cars/train.csv`
   - Put `test.csv` at: `data/raw/used_cars/test.csv`

3. **Run preprocessing:**
   ```bash
   python -m src.preprocessing.cleaning
   ```

4. **Run each notebook:**
   ```bash
   jupyter notebook notebooks/01_eda.ipynb
   jupyter notebook notebooks/02_regression.ipynb
   jupyter notebook notebooks/03_classification.ipynb
   jupyter notebook notebooks/04_clustering.ipynb
   jupyter notebook notebooks/05_association_rules.ipynb
   ```

## Current Status

- **Dataset acquisition:** Zenodo record verified (DOI: 10.5281/zenodo.10457828)
- **License:** CC-BY 4.0 documented
- **Project structure:** Complete
- **Loading utilities:** Implemented (`src.data.loading`)
- **Preprocessing pipeline:** Implemented (`src.preprocessing.cleaning`)
- **Notebooks:** 5 skeleton notebooks created
- **Results:** Placeholder — actual data analysis waiting for CSV files
- **⚠️ Dataset not yet loaded:** Notebooks will fail clearly at data-loading step if
  `train.csv`/`test.csv` are not found, rather than generating fake data

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Ensure dataset is at data/raw/used_cars/train.csv

# 3. Run EDA
jupyter notebook notebooks/01_eda.ipynb

# 4. Run regression
jupyter notebook notebooks/02_regression.ipynb

# 5. Run classification
jupyter notebook notebooks/03_classification.ipynb

# 6. Run clustering
jupyter notebook notebooks/04_clustering.ipynb

# 7. Run association rules
jupyter notebook notebooks/05_association_rules.ipynb
```

## Contact

This is a university Data Mining project. For questions about the dataset or
project structure, refer to the documentation files in the `docs/` directory.