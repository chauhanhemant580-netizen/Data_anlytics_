# Data Cleaning & Reporting Automation

An automated Python ETL and reporting pipeline that ingests raw, messy datasets, applies deterministic data cleaning rules, logs data quality metrics, and outputs styled multi-tab Excel reports alongside visual summary charts.

## Key Features

- **Automated Ingestion & Validation:** Reads CSV/Excel files and standardizes column headers to `snake_case`.
- **Data Cleaning:**
  - Removes exact row duplicates and duplicate transaction IDs.
  - Normalizes inconsistent text casing and trims extra whitespace.
  - Parses dates and strips currency symbols (`$`, `₹`, `,`) into numeric types.
  - Drops rows missing critical keys/dates and imputes missing numeric/categorical fields with audit flags.
- **Automated Reporting:** Generates a formatted multi-sheet Excel workbook (`Regional_Summary`, `Category_Summary`, `Data_Quality_Log`, `Cleaned_Data`) and high-resolution bar charts.
- **CI/CD Scheduling:** Includes a GitHub Actions workflow (`.github/workflows/automate_pipeline.yml`) for scheduled weekly execution and manual triggers.

## Project Structure

```text
data-cleaning-reporting-automation/
├── .github/
│   └── workflows/
│       └── automate_pipeline.yml   # Scheduled GitHub Actions automation
├── data/
│   └── raw/
│       └── raw_sales.csv           # Sample dataset with missing/dirty records
├── output/                         # Generated Excel reports & PNG charts
├── .gitignore
├── pipeline.py                     # Core ETL & reporting script
├── README.md
└── requirements.txt
```

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the pipeline:**
   ```bash
   python pipeline.py
   ```

3. **View outputs:**
   Check the `output/` folder for `automated_sales_report.xlsx` and `visual_summary.png`.
