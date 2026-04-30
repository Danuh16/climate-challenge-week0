# Notebooks

This directory contains all Jupyter notebooks for the project.

| Notebook                  | Branch              | Description                                      |
| ------------------------- | ------------------- | ------------------------------------------------ |
| `ethiopia_eda.ipynb`      | `eda-ethiopia`      | EDA for Ethiopia                                 |
| `kenya_eda.ipynb`         | `eda-kenya`         | EDA for Kenya                                    |
| `sudan_eda.ipynb`         | `eda-sudan`         | EDA for Sudan                                    |
| `tanzania_eda.ipynb`      | `eda-tanzania`      | EDA for Tanzania                                 |
| `nigeria_eda.ipynb`       | `eda-nigeria`       | EDA for Nigeria                                  |
| `compare_countries.ipynb` | `compare-countries` | Cross-country comparison & vulnerability ranking |

## Conventions

- Notebooks are exploratory and tied to a specific task branch.
- Each notebook exports a cleaned CSV to `data/<country>_clean.csv` (gitignored).
- All cells should be re-runnable top-to-bottom (`Kernel → Restart & Run All`).
