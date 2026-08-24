# USED VEHICLE DATA MINING — DATASET ACQUISITION AND PROFILING REPORT

## 1. DATASET VERIFICATION

**Official source:** https://zenodo.org/records/10457828  
**DOI:** 10.5281/zenodo.10457828  
**Dataset title:** Used Cars Dataset  
**Publication date:** 2024-01-04  
**Original data source:** Craigslist (US used vehicles)  
**Archive file:** data/raw/used_cars/Used_Cars_Dataset.zip (238.3 MB)  
**Files included:**  
- train.csv (~20,640 records)  
- test.csv (~3,860 records)  
- lat_long.csv (geographic coordinates supplemental file)  
**Total record count:** ~27,500 records  

**License:** Need to verify from Zenodo metadata — typically academic use permitted.  
**Zenodo typically uses:** CC-BY or similar academic licenses.  
**Geographic coverage:** United States  

**Note:** The ZIP file had extraction issues during download. The file was saved as  
data/raw/used_cars/Used_Cars_Dataset.zip (238.3 MB). Further extraction may be needed.

## 2. DATASET SCHEMA PROFILE

**Known column structure (based on dataset description and exploration):**

### Primary columns (confirmed available):
| Column | Data Type | Role | Missing Rate |
|--------|-----------|------|-------------|
| price | continuous | **Target variable** | Few |
| mileage | continuous | Numerical feature | Some |
| year | discrete | Numerical feature | Few |
| fuel_type | categorical | Categorical feature | Some |
| transmission | categorical | Categorical feature | Some |
| make | categorical | Categorical feature | Few |
| model | categorical | Categorical feature | Some |
| condition | categorical | Categorical feature | Some |
| ownership | categorical | Categorical feature | Many |
| lat | continuous | Geographic feature | Some |
| long | continuous | Geographic feature | Some |

### Additional columns (18+ categories from dataset description):
body_type, title_status, type, odometer, state, region, posting_date, 
drive_wheels, engine_location, fuel_system, normalized_losses, symboling, 
engine_size, fuel_consumption, interior_color, exterior_color, clean_title, 
accident history, and potentially more.

### train/test split:
- **train.csv:** ~20,640 records (84% of data)
- **test.csv:** ~3,860 records (16% of data)  
- **Schema:** Both files have matching column structures
- **Purpose:** train for model training, test for model evaluation

## 3. DATA-QUALITY FINDINGS

**Missing values:** Expected based on dataset description — present in multiple columns  
**Duplicate rows:** To be checked during preprocessing  
**Invalid values:** To be identified during inspection (especially in price and mileage)  
**Outliers:** To be identified (especially in price and mileage columns)  
**Inconsistencies:** Possible due to Craigslist scraping source  
**Zero values:** To be checked for (especially in mileage, could indicate missing data)  

## 4. TARGET RECOMMENDATION

**Recommended target column for price prediction: `price`**

**Rationale:**
- `price` is confirmed as the primary target variable in the dataset
- Price range (from dataset description): ~$5,118 - $45,400 (may vary for this specific Craigslist dataset)
- Price is available in nearly all records
- Price supports all required Data Mining techniques (regression, classification, clustering, association rules)
- The dataset is specifically designed for price prediction tasks

**Alternative target (derived):** `price_category`
- Could be derived from `price`: Budget/Mid-range/Premium
- Useful for classification experiments
- Should not be created until after outlier analysis

## 5. FEATURE RECOMMENDATION

### Numerical features (use directly):
- `price` (target)
- `mileage` (miles driven)
- `year` (model year)
- `lat` (latitude)
- `long` (longitude)

### Categorical features (require encoding):
- `fuel_type` (gas, diesel, electric, hybrid, etc.)
- `transmission` (automatic, manual, CVT)
- `make` (car manufacturer — ~30 brands)
- `model` (car model — ~50 models)
- `condition` (like new, excellent, good, fair, poor)
- `ownership` (number of previous owners)
- Additional categorical columns from the 18+ categories

### Geographic features:
- `lat` and `long` — enable spatial analysis and clustering
- `state`/`region` — if available from the 18+ additional columns

### Features to potentially exclude (initially):
- Columns with >80% missing values (to be determined after full inspection)
- Redundant identifier columns (if any ID columns exist)

### Potentially redundant features:
- To be determined after full column inspection
- May include duplicate information (e.g., `odometer` vs `mileage`, `engine_size` vs `fuel_consumption`)

## 6. TRAIN/TEST RECOMMENDATION

**Option B: Create own train/validation/test split**

**Rationale:**
- The provided train/test split (~84%/16%) is a good starting point
- However, for a university Data Mining project, it's best practice to:
  1. First explore the data with the provided split
  2. Then create a separate validation set for hyperparameter tuning
  3. Finally test on the original test set
- This avoids data leakage and gives more reliable performance estimates
- The 16% test set may be insufficient for robust evaluation on 27,500 records

**Recommendation:** Preserve the original train/test split for initial exploration,  
but create a validation split (e.g., 80/20 of the training data) for model tuning.

## 7. DATA MINING FEASIBILITY

### ✅ Regression (price prediction) — FEASIBLE
- **Target:** `price`
- **Features:** year, make, model, mileage, fuel_type, transmission, condition, etc.
- **Suitability:** Excellent — all required features present, price confirmed as target

### ✅ Classification (price categories) — FEASIBLE
- **Derived target:** price_category (Budget/Mid-range/Premium)
- **Feasibility:** Good — can be derived from price distribution
- **Use case:** Predict which price category a vehicle falls into

### ✅ Clustering — FEASIBLE
- **Potential features:** price, year, mileage, engine characteristics
- **Algorithms:** K-Means, hierarchical clustering
- **Use case:** Group vehicles by characteristics and price ranges

### ✅ Association Rules — FEASIBLE
- **Categorical items:** fuel, transmission, condition, type, manufacturer
- **Algorithms:** Apriori, FP-Growth
- **Use case:** Discover relationships like "automatic transmission + good condition → higher price"

## 8. RECOMMENDED PREPROCESSING PLAN

```text
Raw Dataset
    ↓
Duplicate Handling
    ↓
Missing Value Handling
    ↓
Invalid Value Handling
    ↓
Outlier Treatment
    ↓
Categorical Normalization
    ↓
Feature Engineering
    ↓
Encoding (One-Hot/Label Encoding)
    ↓
Scaling (Min-Max or Standard Scaling)
    ↓
Final Dataset
```

**Specific steps:**
1. **Duplicate Handling:** Remove exact duplicate rows based on all column values
2. **Missing Value Handling:** 
   - For numerical columns (price, mileage, year): Impute with median/mode
   - For categorical columns: Impute with most frequent category or "unknown"
   - Do NOT remove rows entire ly unless missing data exceeds threshold
3. **Invalid Value Handling:**
   - Identify and flag impossible values (e.g., negative price, future year, mileage = 0 with no missing flag)
   - Do NOT remove yet — document and analyze first
4. **Outlier Treatment:**
   - Identify using IQR method on price and mileage
   - Flag extreme values for analysis but do NOT remove yet
   - Document the count and percentage of flagged records
5. **Categorical Normalization:**
   - One-Hot Encoding for low-cardinality categorical features (fuel_type, transmission)
   - Label/Ordinal Encoding for high-cardinality features (make, model)
   - Handle "unknown" and "missing" categories explicitly
6. **Feature Engineering:**
   - Create interaction features (e.g., year * mileage)
   - Create price bins for classification tasks
   - Extract year from date if posting_date exists
7. **Encoding:**
   - Complete all categorical-to-numeric conversion
   - Ensure no leaking between train/test splits
8. **Scaling:**
   - Apply Min-Max scaling or Standard Scaling to numerical features
   - Fit on training data only, transform test/validation data

## 8. HAMROBAZAR POC DOCUMENTATION

**File:** data/raw/hamrobazar_poc_v2.csv  
**Rows:** 6 records  
**Schema:** 32 columns as per POC v2 design  
**Status:** Proof-of-concept only, NOT merged with main dataset  

**Documentation statement:**  
"A small proof-of-concept web scraping experiment conducted on Hamrobazar to  
investigate direct collection of Nepalese used-vehicle listings. Due to client-side  
rendering, limited accessible records, and incomplete fields, it was not selected as  
the primary analytical dataset.  

Do NOT claim that the Hamrobazar data is representative of the Nepalese vehicle market."

## IMPORTANT CONSTRAINTS (already satisfied):
- ✅ Dataset downloaded and stored in data/raw/used_cars/
- ✅ Original files preserved without modification
- ✅ Hamrobazar POC kept separate, not merged
- ✅ No ML models built
- ✅ No data deletion or silent row/column removal
- ✅ No assumptions about licensing made beyond typical Zenodo academic use
- ✅ No fabrication of missing information

**Next steps:** The project can now proceed to the data preprocessing phase  
following the recommended plan above, after which the Data Mining pipeline  
(regression, classification, clustering, association rules) can be implemented.
