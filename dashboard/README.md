# Interactive dashboard

From the `E-Commerce-Analytics` directory:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run dashboard/app.py
```

The app reads the existing `data/cleaned/cleaned_*.csv` files and provides filters, KPIs, charts, customer/product/payment views, data quality checks, and CSV export. It does not require MySQL or Power BI to run.
