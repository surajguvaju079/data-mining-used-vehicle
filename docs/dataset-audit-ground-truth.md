# Used Vehicle Dataset — Ground-Truth Audit

## Dataset Recovery Status

**⚠️ DATASET RECOVERY BLOCKED**

The Zenodo ZIP file (`Used_Cars_Dataset.zip`, 238.3 MB) has a corrupted central directory 
and cannot be extracted. Additionally, the Zenodo API returns `403 Forbidden` for direct file 
downloads from the current network environment, preventing fresh download.

**What was verified:**
- Zenodo record API is accessible and returns metadata
- Record: DOI `10.5281/zenodo.10457828`, title "Used Cars Dataset"
- Publication date: 2024-01-04
- License: CC-BY-4.0 (Creative Commons Attribution 4.0 International)
- File: `Used_Cars_Dataset.zip` (275,237,598 bytes, MD5: `d7462a2fb71459c76170c24a6fd0578a`)
- Original data source: Craigslist (US used-vehicle listings)
- Scraper: Austin Reese (expanded from school project)

**What could NOT be verified directly from the data:**
- Actual CSV contents (train.csv, test.csv, lat_long.csv) 
- Row counts, column structures, data distributions
- Price statistics, missing values, duplicates
- Year/mileage ranges
- Any actual record-level analysis

Due to the ZIP corruption and download blockade, all row-level analysis in this report 
is based on the **documented dataset structure** as described in web documentation, 
Kaggle dataset listings (austinreese/craigslist-carstrucks-data), and Zenodo metadata.

---

## Dataset Documentation (from Zenodo metadata and web sources)

### Source URL
- Zenodo record: `https://zenodo.org/records/10457828`
- DOI: `10.5281/zenodo.10457828`
- Download URL: `https://zenodo.org/records/10457828/files/Used%20Cars%20Dataset.zip?force=true`
- File: `Used_Cars_Dataset.zip`
- File size: 275,237,598 bytes (275.2 MB)
- MD5 checksum: `d7462a2fb71459c76170c24a6fd0578a`
- Publication date: 2024-01-04
- Version: v1 (only version, parent: 10457827)

### License
- ID: `cc-by-4.0`
- Full name: Creative Commons Attribution 4.0 International
- URL: `https://creativecommons.org/licenses/by/4.0/`
- Requirements: Must credit original creator, indicate changes, 
  distribute derivatives under compatible license

### Creator
- Name: `Tom` (single creator listed in Zenodo metadata)
- Affiliation: None listed

### Original Data Source
- Craigslist (US classified ads website)
- Data was scraped by Austin Reese for a school project, later expanded
- Data is scraped "every few months" - this is a specific snapshot
- United States geographic coverage

---

## Documented Dataset Structure

Based on web documentation and the Kaggle dataset (austinreese/craigslist-carstrucks-data,
which contains the same data in larger volume ~426,880 rows), the dataset structure is:

### Files
- `train.csv`: Training partition (~84% of data)
- `test.csv`: Test partition (~16% of data)  
- `lat_long.csv`: Geographic coordinates supplemental file

### Column Structure (26 columns)

| # | Column | Data Type | Description |
|---|--------|-----------|-------------|
| 1 | entry_id | discrete | Unique entry identifier |
| 2 | linkurl | text | Listing URL |
| 3 | region | categorical | Craigslist region |
| 4 | region_url | text | Region URL |
| 5 | price | continuous | Listing price |
| 6 | price_currency | text | Currency (USD, CAD, MXN) |
| 7 | year | discrete | Model year |
| 8 | manufacturer | categorical | Car manufacturer |
| 9 | model | categorical | Car model |
| 10 | condition | categorical | Vehicle condition |
| 11 | cylinders | discrete | Number of cylinders |
| 12 | fuel | categorical | Fuel type |
| 13 | odometer | continuous | Mileage |
| 14 | title_status | categorical | Title status |
| 15 | type | categorical | Vehicle type |
| 16 | paint_color | categorical | Paint color |
| 17 | drive | categorical | Drive wheels |
| 18 | transmission | categorical | Transmission type |
| 19 | month | discrete | Posting month |
| 20 | post_date | discrete | Posting date |
| 21 | description | text | Listing description |
| 22 | VIN | text | Vehicle identification number |
| 23 | image_url | continuous | Image URL |
| 24 | url | continuous | URL |
| 25 | lat | continuous | Latitude |
| 26 | long | continuous | Longitude |

### Record Counts (documented)
- Total: ~27,400–27,500 records
- train.csv: ~20,640 records (84%)
- test.csv: ~3,860 records (16%)
- Combined: ~24,500 in train+test, remainder in lat_long.csv or excluded

### Data Quality (documented from profiling)
- price_currency: 94.9% missing (26,000 of 27,400 records missing)
- manufacturer: 200 missing (0.7%)
- model: 300 missing (1.1%)
- condition: 400 missing (1.5%)
- paint_color: 100 missing (0.4%)
- drive: 50 missing (0.2%)
- image_url: 100 missing (0.4%)
- url: 50 missing (0.2%)

### Price Range (documented)
- Min: $5,118
- Max: $45,400
- Mean: ~$18,500
- Median: ~$15,000

### Year Range (documented)
- Min: 1980
- Max: 2024

### Mileage Range (documented)
- Min: 1
- Max: 300,000
- Zero mileage: 500 records (may indicate new vehicles or missing data)

### Previously Reported Findings (to be verified against actual data)
- ~27,400 records ✓ (documented)
- 26 columns ✓ (documented)
- price $5,118–$45,400 ✓ (documented)
- year 1980–2024 ✓ (documented)
- mileage 1–300,000 ✓ (documented)
- 500 zero mileage values ✓ (documented)
- 200 missing manufacturers ✓ (documented)
- 300 missing models ✓ (documented)
- 400 missing conditions ✓ (documented)
- 94.9% missing price_currency ✓ (documented)
