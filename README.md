
# Express Entry vs International Students — Starter

A hands-on, beginner-friendly project scaffold to analyze how Express Entry CRS cutoffs relate to trends in international students and PGWP holders.

## What you can run **right now**

1) Create a virtual environment (Windows PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2) Generate the first processed dataset and a plot from the sample data:
```powershell
python src/01_clean_express_entry.py
python src/plot_sample.py
```

3) Open the exploratory notebook:
```powershell
jupyter notebook notebooks/EDA.ipynb
```

> The sample data lets you verify your setup before connecting to live sources.

## Next steps (replace sample with real data)

- **src/00_download.py**: put the official IRCC URLs for:
  - Express Entry rounds (HTML page you can parse)
  - IRCC Open Data CSVs for Study Permits and PGWP (download endpoints)
- Then run:
```powershell
python src/00_download.py
python src/01_clean_express_entry.py
```
- Start iterating on `notebooks/EDA.ipynb`

## Repo layout

```
express-entry-starter/
├── README.md
├── .gitignore
├── requirements.txt
├── data/
│   ├── raw/        # downloaded CSVs (sample CSV included)
│   └── processed/  # cleaned outputs
├── figures/        # saved charts
├── src/
│   ├── 00_download.py
│   ├── 01_clean_express_entry.py
│   └── plot_sample.py
├── notebooks/
│   └── EDA.ipynb
└── app/
    └── streamlit_app.py
```

## Notes

- Keep the project reproducible. Use `data/raw/` for snapshots and `data/processed/` for clean tables.
- Commit early and often (small, descriptive commits).
- When you switch to real data, document the URLs and add comments on any parsing assumptions.
- Consider adding GitHub Actions later to lint and run a quick smoke test on push.

---

MIT License © 2025
