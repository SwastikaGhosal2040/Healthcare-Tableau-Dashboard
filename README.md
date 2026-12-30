# Healthcare Tableau Dashboard

An interactive Tableau dashboard of 94,323 hospital admissions (May 2019 to May 2024): who is admitted, for what, for how long, and how much is billed.

![Dashboard](dashboard.png)

## Files

| File | Contents |
|---|---|
| [Healthcare_Dashboard.twbx](Healthcare_Dashboard.twbx) | Tableau workbook with the data included. Built in Tableau 2026.2 |
| [HEALTHCARE PROJECT RAW DATA - Expanded.csv](data/Raw%20data/HEALTHCARE%20PROJECT%20RAW%20DATA%20-%20Expanded.csv) | Raw dataset, 100,000 rows × 15 columns |
| [healthcare_cleaned.csv](data/Cleaned%20data/healthcare_cleaned.csv) | Cleaned dataset, 94,323 rows × 21 columns |
| [clean_healthcare.py](clean_healthcare.py) | Python (pandas) script that cleans the raw file |
| [dashboard.png](dashboard.png) | Image of the dashboard |

## Data cleaning

The raw file has 100,000 rows and 15 columns.

| Issue | Action |
|---|---|
| 5,677 repeated admissions (every field equal, or only the age differs by up to 5 years) | Kept the first copy, leaving 94,323 rows |
| Random letter case in names (`maTTHEW weAVEr`) | Changed to proper case |
| Scrambled hospital names (`LLC Smith`) | Reordered (`Smith LLC`). The original is in `Hospital (Raw)` |
| 174 negative bills | Kept, and marked in `Billing Flag` |

Added columns: `Admission ID`, `Length of Stay`, `Admission Year`, `Age Group`, `Hospital (Raw)`, `Billing Flag`.

To run the script:

```
python clean_healthcare.py "data/Raw data/HEALTHCARE PROJECT RAW DATA - Expanded.csv" "data/Cleaned data/healthcare_cleaned.csv"
```

## Dashboard

- **KPIs:** patients, admissions, total billing, average bill, average stay, average age
- **Charts:** area (monthly admissions), pie (age category), bubble (medical conditions), heatmap table (blood group by gender), stacked columns (admission type), treemap (insurers), bars (top 10 hospitals)
- **Filters:** year, admission type, condition, insurer, gender, hospital. Clicking most charts also filters the others

## What the data shows

- 67,257 patients (counted by unique name) and 223.1 Cr billed (1 Cr = 10 million)
- Average bill is 23,650 and average stay is 10.8 days
- Cancer has the highest average bill (34,163) and the longest average stay (14.3 days)
- Adults are 57.4% of admissions, senior citizens 40.0% and minors 2.5%

## Limitations

- **This is practice data, not real medical evidence.** It is an expanded version of a synthetic Kaggle healthcare dataset (prasad22). The cost differences between conditions come from the added records; the original records show almost none.
- Patients with the same name are counted as one person.
- The data does not state a currency.
- 2019 and 2024 are partial years. The monthly chart shows complete months only.

## Author

[Swastika Ghosal](https://www.linkedin.com/in/swastika-ghosal-731051298)
