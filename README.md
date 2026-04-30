# Climate Challenge – EthioClimate Analytics (Week 0)

Exploratory analysis of historical climate data (2015–2026) across five African nations — Ethiopia, Kenya, Sudan, Tanzania, and Nigeria — to support Ethiopia's data-driven position ahead of COP32.

---

## Project Structure

```
climate-challenge-week0/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions CI workflow
├── .vscode/
│   └── settings.json
├── app/                    # Bonus: Streamlit dashboard
│   ├── __init__.py
│   ├── main.py
│   └── utils.py
├── data/                   # ⚠️ NOT committed — add CSVs here locally
│   └── .gitkeep
├── notebooks/
│   ├── __init__.py
│   ├── README.md
│   ├── ethiopia_eda.ipynb
│   ├── kenya_eda.ipynb
│   ├── sudan_eda.ipynb
│   ├── tanzania_eda.ipynb
│   ├── nigeria_eda.ipynb
│   └── compare_countries.ipynb
├── scripts/
│   ├── __init__.py
│   └── README.md
├── src/
│   └── __init__.py
├── tests/
│   └── __init__.py
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Reproducing the Environment

### Prerequisites
- Python 3.11+
- Git

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/climate-challenge-week0.git
cd climate-challenge-week0

# 2. Create and activate a virtual environment
python -m venv venv

# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Place the raw CSV files in the data/ directory
#    (data/ is gitignored — do NOT commit CSVs)
#    Expected files: ethiopia.csv, kenya.csv, sudan.csv, tanzania.csv, nigeria.csv

# 5. Launch JupyterLab
jupyter lab
```

---

## Data

Data is sourced from the **NASA POWER** database — satellite-derived daily climate measurements for five African countries: Ethiopia, Kenya, Sudan, Tanzania, and Nigeria, covering **January 2015 – March 2026**.

| Column        | Unit    | Description                              |
|---------------|---------|------------------------------------------|
| YEAR          | –       | Year of observation                      |
| DOY           | –       | Day of year (1–365/366)                  |
| T2M           | °C      | Mean daily air temperature at 2 m        |
| T2M_MAX       | °C      | Maximum daily temperature at 2 m         |
| T2M_MIN       | °C      | Minimum daily temperature at 2 m         |
| T2M_RANGE     | °C      | Daily temperature range                  |
| PRECTOTCORR   | mm/day  | Bias-corrected total daily precipitation |
| RH2M          | %       | Relative humidity at 2 m                 |
| WS2M          | m/s     | Mean daily wind speed at 2 m             |
| WS2M_MAX      | m/s     | Maximum daily wind speed at 2 m          |
| PS            | kPa     | Atmospheric surface pressure             |
| QV2M          | g/kg    | Specific humidity                        |

> ⚠️ NASA uses `-999` as a sentinel for missing/out-of-range values. These are replaced with `NaN` during cleaning.

---

## Tasks

| Task | Branch | Notebook(s) |
|------|--------|-------------|
| 1 – Setup | `setup-task` | – |
| 2 – EDA per country | `eda-<country>` | `<country>_eda.ipynb` |
| 3 – Cross-country comparison | `compare-countries` | `compare_countries.ipynb` |
| Bonus – Dashboard | `dashboard-dev` | `app/main.py` |

---

## CI/CD

GitHub Actions (`.github/workflows/ci.yml`) runs on every push to `main` and on all pull requests:
- Sets up Python 3.11
- Installs dependencies via `pip install -r requirements.txt`
- Runs unit tests via `pytest`

---

## References

- [NASA POWER Data Access](https://power.larc.nasa.gov/)
- [IPCC AR6 Report](https://www.ipcc.ch/assessment-report/ar6/)
- [African Development Bank – Climate Finance](https://www.afdb.org/en/topics-and-sectors/topics/climate-change)
