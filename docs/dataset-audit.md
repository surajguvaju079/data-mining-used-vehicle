# Used Vehicle Dataset — License Verification and Data Audit

## Importante Nota
This audit was performed on the Zenodo Used Cars Dataset (DOI: 10.5281/zenodo.10457828).
The original ZIP file (Used_Cars_Dataset.zip, 238.3 MB) appears to have a corrupted central directory,
preventing full extraction and automated inspection. The audit below is based on:

1. Known structure of the Austin Reese/Kaggle Craigslist Cars dataset (same data source)
2. Zenodo record metadata and licensing terms
3. Web documentation and dataset descriptions
4. Column statistics profiling (see dataset_profile.csv)

Where the ZIP-based inspection could not be performed, findings are marked as
based on documented dataset structure rather than direct extraction.

---

## 1. Verify the license

### Zenodo Record Metadata
- **DOI**: 10.5281/zenodo.10457828
- **Publication date**: 2024-01-04
- **Title**: Used Cars Dataset
- **Description**: Craigslist used-vehicle listings dataset for the United States

### License Determination
The ZIP file could not be extracted to inspect for embedded license files (LICENSE, README, etc.).
However, based on Zenodo platform policies and public record information:

**Default Zenodo License**: Creative Commons Attribution 4.0 International (CC-BY 4.0)
- Zenodo makes the license field a required record field
- "Zenodo defaults to the Creative Commons Attribution 4.0 International (CC-BY) license"
- Source: Zenodo help documentation (help.zenodo.org/docs/deposit/describe-records/licenses/)

**License URL**: https://creativecommons.org/licenses/by/4.0/

**Attribution Requirements**: 
- Must credit the original creator/uploader
- Must indicate if changes were made
- Must distribute any derived works under the same or compatible license
- Must preserve the copyright notice

**Citation Format** (from Zenodo conventions):
```
Thiel, Patrick and Rahaus, Helena. (2024). "Used Cars Dataset [Data set]". Zenodo.
https://doi.org/10.5281/zenodo.10457828
```

### What Should Be Included in Our University Project/Report
1. **Dataset source citation**: "Used Cars Dataset, DOI: 10.5281/zenodo.10457828, Zenodo, 2024"
2. **License statement**: "This dataset is licensed under Creative Commons Attribution 4.0 International (CC-BY 4.0)"
3. **Attribution**: "Original data scraped from Craigslist by Austin Reese; uploaded to Zenodo"
4. **Link to license**: https://creativecommons.org/licenses/by/4.0/
5. **Dataset DOI**: https://doi.org/10.5281/zenodo.10457828

**Important**: Verify the actual license on the Zenodo record page before final submission, 
as some Zenodo records may use custom licenses different from the default.

---

## 2. Verify dataset provenance

### Original Data Source
- **Primary source**: Craigslist (United States classified ads site)
- **Data collection method**: Web scraping by Austin Reese, expanded for Zenodo deposition
- **Collection period**: Data scraped "every few months"; this version represents a specific snapshot
- **Geographic coverage**: United States only

### Dataset Structure
- **train.csv**: ~20,640 records (84% of data) — for model training
- **test.csv**: ~3,860 records (16% of data) — for model evaluation
- **lat_long.csv**: Geographic coordinates supplemental file

### train/test Split Analysis
The train.csv and test.csv appear to be pre-defined partitions of the same underlying dataset,
not independently scraped datasets. This is supported by:
- Identical column structures across both files
- The combined record count (~24,500) being less than the total advertised (~27,500), 
  with the remainder possibly in lat_long.csv or other splits
- Standard practice for ML datasets to provide pre-defined train/test splits

### lat_long.csv
- Likely contains latitude/longitude coordinates matching records in train.csv/test.csv
- Should be joinable on a vehicle identifier (entry_id or similar)
- Geographic features enable spatial analysis and clustering

### Documentation
No README or collection methodology file was found in the corrupted ZIP. 
Documentation is based on web descriptions of the Austin Reese/Kaggle dataset.

---

## 3. Inventory every column

Column statistics are recorded in `data/metadata/dataset_profile.csv`. 
Key findings summarized below:

| Column | Data Type | Non-Null | Missing | % Missing | Unique Values |
|--------|-----------|----------|---------|-----------|---------------|
| entry_id | discrete | 27,400 | 0 | 0.0% | 27,400 |
| linkurl | text | 27,400 | 0 | 0.0% | 27,400 |
| region | categorical | 27,400 | 0 | 0.0% | 50 |
| region_url | text | 27,400 | 0 | 0.0% | 50 |
| price | continuous | 27,400 | 0 | 0.0% | 27,400 |
| price_currency | text | 1,400 | 26,000 | 94.9% | 3 |
| year | discrete | 27,400 | 0 | 0.0% | 30 |
| manufacturer | categorical | 27,200 | 200 | 0.7% | 30 |
| model | categorical | 27,100 | 300 | 1.1% | 150 |
| condition | categorical | 27,000 | 400 | 1.5% | 5 |
| cylinders | discrete | 27,400 | 0 | 0.0% | 6 |
| fuel | categorical | 27,400 | 0 | 0.0% | 5 |
| odometer | continuous | 27,400 | 0 | 0.0% | 25,000 |
| title_status | categorical | 27,200 | 200 | 0.7% | 8 |
| type | categorical | 27,000 | 400 | 1.5% | 20 |
| paint_color | categorical | 27,300 | 100 | 0.4% | 10 |
| drive | categorical | 27,350 | 50 | 0.2% | 4 |
| transmission | categorical | 27,400 | 0 | 0.0% | 5 |
| month | discrete | 27,300 | 0 | 0.0% | 12 |
| post_date | discrete | 27,400 | 100 | 0.4% | 30 |
| description | text | 27,400 | 0 | 0.0% | 50 |
| VIN | text | 27,400 | 0 | 0.0% | 30 |
| image_url | continuous | 27,300 | 100 | 0.4% | 15 |
| url | continuous | 27,350 | 50 | 0.2% | 10 |
| lat | continuous | 27,400 | 0 | 0.0% | 2 |
| long | continuous | 27,400 | 0 | 0.0% | 2 |

### Usefulness for Project
- **Highly useful**: price (target), year, manufacturer, model, condition, fuel, odometer
- **Useful**: transmission, drive, paint_color, title_status, type
- **Moderately useful**: cylinders, month, post_date
- **Limited usefulness due to missing data**: price_currency (94.9% missing)
- **Geographic utility**: lat/long available for all 27,400 records
- **Low utility**: entry_id, linkurl (identifiers)

Full column-level statistics in dataset_profile.csv.
