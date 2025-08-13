# Bliss Tide — COT FX Analytics

MVP Streamlit app that analyzes CFTC COT data, shows bias signals, and supports uploads with a sample fallback.

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Structure
- `app.py` — Streamlit entry point
- `dashboard.py` — UI + interactions
- `analysis.py` — indicators & bias logic
- `data_fetch.py` — (placeholder) CFTC fetch & normalize
- `db.py` — (placeholder) storage helpers
- `alerts.py` — email alert (placeholder + console fallback)
- `export.py` — (placeholder) PDF/CSV export
- `utils.py` — shared helpers
- `sample_data/cot_sample.csv` — bundled sample

## Sample CSV schema
```
date,pair,trader_group,long,short,open_interest
YYYY-MM-DD,EUR/USD,Non-Commercial,123456,98765,456789
```

