# Can bank ratios predict bad loans? Brazilian banks, 2014–2024

Durval Reis – Advanced Data Analytics, UNIL HEC Lausanne, autumn 2026

## What this project does
I use quarterly data from the Banco Central do Brasil on 1,131 banks (34,684 bank-quarters, 2014–2024)
to test whether a bank's capital, loan growth and liquidity help predict its share of high-risk loans
(rated E–H) in the next quarter, beyond the share it has today. I compare a simple "same as now" forecast
with Elastic Net, Random Forest and XGBoost, tested on 2022, 2023 and 2024. The main finding: the current
share carries almost all the information, and no model beats "same as now" by more than about 1%.

## Data
- Source: Banco Central do Brasil, IFData (https://www3.bcb.gov.br/ifdata/), downloaded through its public API.
- Licence: Open Data Commons Open Database License (ODbL).
- The raw files are included in `data/raw/`, so nothing has to be downloaded again.

## How to run
1. Use Python 3.12 and install the packages, from the repository folder:
   ```
   pip install -r requirements.txt
   ```
2. Run the files in this order. Each notebook runs from top to bottom in a fresh kernel.

| Step | File | What it does | Time |
|---|---|---|---|
| 1 | `code/01_get_data.py` (`python code/01_get_data.py download`) | Downloads the raw data; skips files that are already there | seconds (about 10–15 min if downloading) |
| – | `code/01b_first_look.ipynb` (optional) | First look at the raw data, made for the proposal meeting | under 1 min |
| 2 | `code/02_clean.ipynb` | Builds the clean bank-quarter table | under 1 min |
| 3 | `code/03_model.ipynb` | Trains and tests all models, saves the results | about 5–10 min |
| 4 | `code/04_figures.ipynb` | Makes every table and figure of the paper | under 1 min |

No resources beyond a normal laptop or the course's Nuvolos workspace are needed.

## Folders
- `code/` – the scripts and notebooks above, plus `helpers.py` (shared functions)
- `data/raw/` – the downloaded IFData files
- `data/processed/` – the clean table and the sample-construction tables
- `results/` – all forecasts and error tables from `03_model.ipynb`
- `figures/` – the tables (`.tex`) and figures (`.png`) used in the paper
- `Reis_Durval_BCBs_Paper.pdf` – the paper
- `video.mp4` – the video presentation

## Use of AI
Claude (Anthropic) helped draft code and explained methods; I adapted, ran and checked every step.
Details are in the appendix of the paper.