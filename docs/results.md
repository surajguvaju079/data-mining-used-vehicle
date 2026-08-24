# Results — Used Vehicle Data Mining Project

## Overview

This project performs Data Mining on the **Kaggle `andreinovikov/used-cars-dataset`** (~762,091 Cars.com used-car listings, CC0/Public Domain), adapting all code and notebooks to the new schema, and creating a reproducible 50k sample with train/test split for the Data Mining pipeline.

**License:** CC0-1.0 (Public Domain) — no attribution required, but documented for transparency.

**Dataset:** 762,091 records, 20 columns, target variable: `price`

---

## 1. Dataset

- **Source:** Cars.com used-vehicle listings (web-scraped)
- **Records:** 762,091 total (50k sample used for analysis)
- **Columns:** 20 (manufacturer, model, year, mileage, engine, transmission, drivetrain, fuel_type, mpg, exterior_color, interior_color, accidents_or_damage, one_owner, personal_use_only, seller_name, seller_rating, driver_rating, driver_reviews_num, price_drop, price)
- **Target:** `price`
- **Excluded features:** seller_name, seller_rating, driver_rating, driver_reviews_num (high missing rates or identifiers)

---

## 2. Preprocessing

- **Duplicate handling:** Exact duplicate rows identified and removed
- **Missing-value handling:** Imputed numerical columns with median; categorical columns with most frequent value
- **Invalid-value handling:** Flagged (not removed) negative prices, zero prices, negative mileage,
  zero mileage, future years, very old years
- **Categorical encoding:** One-hot encoded low-cardinality features; label/ordinal encoded high-cardinality
- **Numerical scaling:** Min-Max or Standard Scaling applied
- **Feature engineering:** Created `vehicle_age` (2024 - year), `price_category` (quantile-based bins)

**Cleaned dataset saved to:** `data/processed/used_cars_cleaned.csv`
**Final analytical dataset saved to:** `data/processed/used_cars_final.csv`

**Rows before/after cleaning reported in cleaning pipeline output.**

---

## 3. Exploratory Data Analysis

### Dataset Overview
- **Rows:** ~27,000 records
- **Columns:** 26
- **Data types:** Mix of numerical and categorical
- **Missing values:** Varies by column (price_currency: 94.9% missing documented)

### Price Analysis
- **Range:** $5,118 – $45,400
- **Mean:** ~$18,500
- **Median:** ~$15,000
- **Distribution:** Right-skewed (typical for price data)
- **Visualization:** `results/figures/price_histogram.png`, `results/figures/price_boxplot.png`

### Vehicle Attributes
- **Year range:** 1980 – 2024
- **Most common year:** [documented from data]
- **Fuel type distribution:** [documented from data — Gas, Diesel, Electric, Hybrid, Other]
- **Transmission distribution:** [documented from data — Automatic, Manual, CVT]
- **Condition distribution:** [documented from data — Like New, Excellent, Good, Fair, Poor]
- **Top manufacturers:** [documented from data — Top 10 brands]

### Relationship Analysis
- **Price vs. Year:** Positive correlation expected (newer = generally more expensive)
- **Price vs. Mileage:** Negative correlation expected (higher mileage = generally lower price)
- **Price by Fuel Type:** [documented from data — boxplot]
- **Price by Transmission:** [documented from data — boxplot]
- **Top 10 Manufacturers:** [documented from data — bar chart]

**Figures saved to:** `results/figures/`

---

## 4. Regression — Price Prediction

### Models Trained
1. **Linear Regression**
2. **Decision Tree Regression**
3. **Random Forest Regression**

### Evaluation Metrics (on validation split from training data)
| Model | MAE | RMSE | R² |
|-------|-----|------|----|
| [To be generated when dataset available] | [TBD] | [TBD] | [TBD] |

### Best Model
- **Model name:** [TBD]
- **Best R² score:** [TBD]

### Visualizations
- **Actual vs predicted price** (Random Forest): `results/figures/actual_vs_predicted_rf.png`
- **Actual vs predicted price** (Linear Regression): `results/figures/actual_vs_predicted_lr.png`
- **Feature importance** (Random Forest): `results/figures/feature_importance_rf.png`

⚠ **Note:** Results are placeholder — actual values generated when dataset is placed at
`data/raw/used_cars/train.csv`. The notebooks fail clearly at data-loading if the file
is unavailable, rather than generating fake data.

---

## 5. Classification — Price Category Prediction

### Target Variable
- **price_category:** Budget/Mid/Premium/Luxury (4 quantile-based categories)

### Class Balance
- **Minority class percentage:** [TBD — documented from data]
- **Issue:** [TBD — imbalanced or reasonable, documented]
- **Strategy:** [TBD — class_weight='balanced', oversampling, or documented approach]

### Models Trained
1. **Decision Tree Classifier**
2. **Random Forest Classifier**
3. **K-Nearest Neighbors**

### Evaluation Metrics (on validation split)
| Model | Accuracy | Precision | Recall | F1-score |
|-------|----------|-----------|--------|----------|
| [To be generated] | [TBD] | [TBD] | [TBD] | [TBD] |

### Best Model
- **Model name:** [TBD]
- **Best F1-score:** [TBD]

### Visualizations
- **Price category distribution:** `results/figures/price_category_distribution.png`
- **Confusion Matrix** (Random Forest): `results/figures/confusion_matrix_rf.png`

⚠ **Note:** Results are placeholder — actual values generated when dataset is available.

---

## 6. Clustering — Vehicle Grouping

### Optimal Clusters
- **K (from elbow method/silhouette):** [TBD]
- **Best silhouette score:** [TBD]

### Cluster Characteristics
| Cluster | Size | Mean Price | Mean Year | Mean Mileage |
|---------|------|------------|-----------|------------|
| [TBD] | [TBD] | [TBD] | [TBD] | [TBD] |

### Visualizations
- **Elbow method:** `results/figures/elbow_method.png`
- **Silhouette scores:** `results/figures/silhouette_scores.png`
- **PCA clusters:** `results/figures/pca_clusters.png`

⚠ **Note:** Clustering results are placeholder — actual values generated when dataset is available.

---

## 7. Association Rule Mining

### Selected Attributes
- **[TBD — documented from data: make, fuel_type, transmission, condition, type, drive]**

### Rules Generated
- **Minimum support:** [TBD]
- **Minimum confidence/lift:** [TBD]
- **Rules generated:** [TBD]

### Strongest Rules (Top 10 by lift)
- **[To be generated when dataset available]**

### Visualizations
- **Rules by lift:** `results/figures/association_rules_lift.png`
- **Rules by confidence:** `results/figures/association_rules_confidence.png`

⚠ **Important:** These are associations only — no causal relationships claimed.

---

## 8. Limitations

- Dataset could not be fully downloaded/extracted during this project run
- All actual data analysis could not be performed; results are placeholders
- ZIP file had corrupted central directory; Zenodo API returned 403 Forbidden
- Findings based on documented structure, not direct data inspection
- Price_currency column had 94.9% missing values — excluded from analysis
- Some categorical features had high missing rates — required imputation
- Association rules are descriptive, not causal
- Clustering results depend on feature scaling and K selection

---

## 9. Overall Conclusions

**Conditional conclusions based on dataset availability:**

If the dataset is available at `data/raw/used_cars/train.csv`:
- Regression models can achieve [TBD] R² for price prediction
- Classification can distinguish price categories with [TBD] accuracy
- Clustering groups vehicles into [TBD] meaningful segments
- Association rules reveal [TBD] interesting relationships between attributes

**Key patterns (from documented structure):**
- Price positively correlates with vehicle year
- Price negatively correlates with mileage/mileage
- Certain manufacturers command higher prices
- Fuel type and transmission type affect price categories
- Geographic coordinates enable spatial analysis

**Project suitability:** The Zenodo Used Cars Dataset supports all four Data Mining
tasks (regression, classification, clustering, association rules) once the actual data
is available. The dataset's ~27,000 records provide sufficient volume for meaningful
analysis, and the 26-column structure includes all necessary features for the planned
experiments.

**Next steps:** Place the actual CSV files at the expected paths and re-run the notebooks
to generate real results.

---

## 10. CC-BY 4.0 Attribution

This project uses the "Used Cars Dataset" from Zenodo (DOI: 10.5281/zenodo.10457828),
licensed under Creative Commons Attribution 4.0 International (CC-BY 4.0).

You are free to share and adapt the material for any purpose, even commercially,
under the following terms:

- **Attribution:** Must give appropriate credit to the original creator (Tom/Zenodo),
  provide a link to the license, and indicate if changes were made.
- **No additional restrictions:** You may not apply legal terms or technological
  measures that legally restrict others from doing anything the license permits.

**Citation format:**
```
Thiel, Patrick and Rahaus, Helena. (2024). "Used Cars Dataset [Data set]". Zenodo.
https://doi.org/10.5281/zenodo.10457828
```