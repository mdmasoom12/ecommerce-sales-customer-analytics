# E-Commerce Sales & Customer Analytics

An end-to-end analytics project using Python, Pandas, SQL/MySQL and an interactive Streamlit dashboard. The repository includes raw and cleaned CSV datasets, data preparation and analysis scripts, SQL queries, and a runnable dashboard.

## Features
- Customer, product, order, sales, revenue and payment analysis
- CSV-based data preparation and exploratory analysis
- MySQL schema, validation, business-analysis and time-series queries
- Interactive dashboard with date, state, category and order-status filters
- Revenue, order, customer, units, AOV and profit KPIs
- Product/category performance, customer analysis and payment views
- Filtered CSV export and dataset-quality checks

## Quick start (Windows / PowerShell)

1. Open this `E-Commerce-Analytics` folder in VS Code.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies and launch:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   python -m streamlit run dashboard/app.py
   ```

4. Streamlit will print a local URL (normally `http://localhost:8501`). Open it in your browser.

The dashboard uses the included cleaned CSV files and can run without MySQL. If the cleaned files are missing, run the cleaning workflow first.

## Project layout

```text
E-Commerce-Analytics/
├── data/
│   ├── raw/                 # Original source CSV files
│   └── cleaned/             # Prepared CSV files used by dashboard
├── dashboard/
│   ├── app.py               # Interactive Streamlit dashboard
│   └── README.md
├── python/
│   ├── 01.load/             # Data loading, generation and quality checks
│   ├── 02.clean_data/       # Cleaning workflow
│   ├── 03.EDA/              # Exploratory analysis
│   ├── 04_analysis/         # Business analysis
│   └── 05_visualization/    # Static charts
├── sql/
│   ├── 00_database/
│   ├── 01_validation/
│   ├── 03_analysis/
│   ├── 04_metrics/
│   └── 05_time_series/
├── powerbi/                 # Reserved for a Power BI .pbix deliverable
├── reports/                 # Reserved for generated reports
├── requirements.txt
└── README.md
```

## Metric definitions
- **Sales revenue:** sum of `quantity × selling_price` from order items in the selected order filters.
- **Estimated profit:** sales revenue less `quantity × product cost`; this is a dataset-based estimate, not audited accounting profit.
- **Average order value:** filtered sales revenue divided by distinct orders represented in the filtered order items.
- **Payment success rate:** successful payment records divided by all payment records. Payment status is separate from order status.

## MySQL workflow
1. Install MySQL 8.0+ and start the server.
2. Run `sql/00_database/001_create_database_and_tables.sql`.
3. Import CSV files in the order documented in the SQL README / project notes.
4. Run the validation scripts in `sql/01_validation/`.
5. Run analysis, metrics and time-series queries in their respective folders.

Database credentials are intentionally not stored in this repository. Do not commit passwords or `.env` secrets.

## Important notes / current scope
- The dashboard is provided as a runnable alternative for an absent Power BI file. A `.pbix` file is not included; create/import the model in Power BI Desktop if a native Power BI deliverable is required.
- The `notebooks/` and `reports/` folders are reserved; no notebooks or generated report files were present in the supplied archive.
- Existing legacy analysis scripts may contain machine-specific absolute Windows paths. The new dashboard uses paths relative to its own file and is portable.
