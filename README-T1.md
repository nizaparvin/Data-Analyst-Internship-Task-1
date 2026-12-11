# Netflix Movies and TV Shows — Data Cleaning (Task 1)

## Objective
Clean and prepare the Netflix titles dataset by checking missing values, duplicates, inconsistent text formatting, column names, dates and data types.

## Dataset
- Source file: `netflix_titles.csv`
- Original shape: 8807 rows × 12 columns
- Cleaned shape: 8807 rows × 12 columns

## Files
- `Netflix_Cleaned.xlsx` — cleaned data plus missing-value and quality-check sheets
- `Netflix_Cleaned.csv` — cleaned dataset in CSV format
- `Cleaning_Summary.docx` — summary of the cleaning decisions and results
- `clean_netflix.py` — reproducible Pandas script
- `netflix_titles.csv` — original raw dataset (include this in the repository if its dataset licence/terms allow redistribution; otherwise provide the source link)

## Cleaning steps
1. Standardized column names to lowercase snake_case.
2. Trimmed leading/trailing spaces and treated empty strings as missing.
3. Standardized `type` values to title case.
4. Converted `date_added` to `dd-mm-yyyy`; original blank dates remain blank.
5. Replaced missing `director`, `cast`, `country`, `rating`, and `duration` values with `Not Available`.
6. Checked and removed exact duplicate rows.
7. Checked `show_id` for duplicate identifiers.
8. Kept `release_year` as a nullable integer.

## Results
- Missing-value counts are documented in the `Missing_Values` sheet.
- Dataset quality checks are documented in the `Quality_Checks` sheet.
- No missing date values were invented.

## Reproduce
Install dependencies:
```bash
pip install pandas openpyxl
```
Place `netflix_titles.csv` in the same folder and run:
```bash
python clean_netflix.py
```

## Dataset source
https://www.kaggle.com/datasets/shivamb/netflix-shows
