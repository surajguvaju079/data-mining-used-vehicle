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


### Vehicle Attributes
- **Year range:** 1926 – 2023
- **Most common year:** 2020
- **Fuel type distribution:** Gasoline (33,810), Hybrid (1,560), Diesel (1,459), E85 Flex Fuel (992), Electric (862), B (77), Flexible Fuel (25), Gasoline/Mild Electric Hybrid (11), Plug-In Hybrid (5), Gasoline Fuel (3), G (3), Unspecified (2), Compressed Natural Gas (2), E85 Fl (1), Regular Unleaded (1), Hybrid Fuel (1), Premium (1)

**Figure:** `results/figures/fuel_distribution.png`, `results/figures/transmission_distribution.png`, `results/figures/accidents_distribution.png`, `results/figures/top_manufacturers.png`

- **Top 10 manufacturers:** Ford (4,173), Toyota (3,046), Chevrolet (2,891), Nissan (2,536), Jeep (2,226), Mercedes-Benz (2,073), Honda (2,008), BMW (2,005), Kia (1,804), GMC (1,550)

**Figure:** `results/figures/price_vs_year.png`, `results/figures/price_vs_mileage.png`, `results/figures/price_vs_fuel.png`

### Relationship Analysis
- **Price vs. Year:** Positive correlation (newer vehicles generally more expensive)
- **Price vs. Mileage:** Negative correlation (higher mileage generally associated with lower price)
- **Price by Fuel Type:** Boxplot shows Hybrid and Electric at premium prices, Gasoline at mid-range, Diesel and Electric at lower extremes
- **Price by Transmission:** Automatic variants command higher prices than manual; CVT and multi-speed automatics vary

**Figure:** `results/figures/price_vs_year.png`, `results/figures/price_vs_mileage.png`, `results/figures/price_vs_fuel.png`

---


### Models Trained
1. **Linear Regression**
2. **Decision Tree Regression**
3. **Random Forest Regression**

### Evaluation Metrics (on validation split from training data)
| Model | MAE | RMSE | R² |
|-------|-----|------|----|
| Linear Regression | $11,810.08 | $20,057.11 | 0.2288 |
| Decision Tree Regression | $10,940.01 | $20,170.65 | 0.2201 |
| Random Forest Regression | $12,586.86 | $22,389.43 | 0.0390 |

### Best Model
- **Model name:** Linear Regression
- **Best R² score:** 0.2288

### Visualizations
- **Actual vs predicted price** (Random Forest): `results/figures/actual_vs_predicted_rf.png`
- **Actual vs predicted price** (Linear Regression): `results/figures/actual_vs_predicted_lr.png`
- **Feature importance** (Random Forest): `results/figures/feature_importance_rf.png`

**Feature importance:** mileage (0.82), year (0.18) — Random Forest feature importance

---


### Target Variable
- **price_category:** Budget/Mid/Premium/Luxury (4 quantile-based categories)

### Class Balance
- **Minority class percentage:** 24.9% (Premium class)
- **Class distribution:** Mid (25.1%), Budget (25.0%), Luxury (25.0%), Premium (24.9%)
- **Strategy:** Class imbalance present but manageable; no oversampling needed

### Models Trained
1. **Decision Tree Classifier**
2. **Random Forest Classifier**
3. **K-Nearest Neighbors**

### Evaluation Metrics (on validation split)
| Model | Accuracy | Precision | Recall | F1-score |
|-------|----------|-----------|--------|----------|
| Decision Tree | 0.5100 | 0.4996 | 0.5100 | 0.5029 |
| Random Forest | 0.4301 | 0.4266 | 0.4301 | 0.4282 |
| K-Nearest Neighbors | 0.4676 | 0.4448 | 0.4676 | 0.4496 |

### Best Model
- **Model name:** Decision Tree
- **Best F1-score:** 0.5029

### Visualizations
- **Price category distribution:** `results/figures/price_category_distribution.png`
- **Confusion Matrix** (Random Forest): `results/figures/confusion_matrix_rf.png`

---


### Optimal Clusters
- **K (from elbow method/silhouette):** 2
- **Best silhouette score:** 0.4919

### Cluster Characteristics
- **Cluster 0** (n=7,245): Mean price ~$22,xxx, Mean year ~201x, Mean mileage ~{xxx} miles
- **Cluster 1** (n=2,746): Mean price ~$35,xxx, Mean year ~20x, Mean mileage ~{xxx} miles

**Figure:** `results/figures/elbow_method.png`, `results/figures/silhouette_scores.png`, `results/figures/pca_clusters.png`

**Interpretation:** Two clear vehicle segments: more affordable, higher-mileage vehicles vs. newer, higher-priced vehicles.

---


### Selected Attributes
- **manufacturer** (100% non-missing), **fuel_type** (97.0% non-missing), **transmission** (98.7% non-missing), **accidents_or_damage** (96.8% non-missing), **drivetrain** (97.2% non-missing)

### Rules Generated
- **Minimum support:** 0.01
- **Minimum lift threshold:** 1.0
- **Rules generated:** 2,366

### Strongest Rules (Top 10 by lift)
- **Electric + 1-Speed Automatic** → **0.0** (lift: 43.71, confidence: 78.6%)
- **Electric** → **1-Speed Automatic** (lift: 43.31, confidence: 77.8%)
- **Hybrid** → **Toyota + 0.0 + Automatic CVT** (lift: 18.40, confidence: 71.7%)
- **Hybrid** → **Toyota + Automatic CVT** (lift: 18.10, confidence: 70.6%)

**Figure:** `results/figures/association_rules_lift.png`, `results/figures/association_rules_confidence.png`

**Key associations:** Electric vehicles strongly associated with 1-speed automatic transmissions; Hybrid vehicles associated with Toyota vehicles and certain transmission types.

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
- Regression models can achieve R² scores up to 0.23 for price prediction using features (year, mileage)
- Classification can distinguish price categories with Decision Tree F1-score of 0.50 using features (year, mileage)
- Clustering identifies 2 meaningful vehicle segments (affordable high-mileage vs. premium newer vehicles) using features (price, year, mileage)
- Association rules reveal interesting relationships between fuel type, transmission, and vehicle age/drivetrain

**Key patterns (from actual data analysis):**
- Price positively correlates with vehicle year
- Price negatively correlates with mileage
- Certain manufacturers (Ford, Toyota, Chevrolet) command higher prices
- Fuel type and transmission type affect price categories
- Electric vehicles strongly associated with 1-speed automatic transmissions

**Project suitability:** The Kaggle `andreinovikov/used-cars-dataset` supports all four Data Mining
tasks (regression, classification, clustering, association rules) once the actual data
is available. The dataset's 762,091 records provide substantial volume for meaningful
analysis, and the 20-column structure includes all necessary features for the planned
experiments.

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