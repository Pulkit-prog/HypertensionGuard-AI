# HypertensionGuard AI

HypertensionGuard AI is an educational Streamlit prototype with a medicine
lookup limited to five antihypertensive profiles in the supplied study
reference. It is not a medical device, prescribing tool, or
clinically validated decision-support system.

## Evidence and safety status

The lookup uses only the five medicine summaries and interaction examples
structured from the supplied reference. It is a study summary, not an
independently verified product label or comprehensive interaction database.
The app preserves the PDF's “common side effects” and “important ADRs”
categories; it does not infer that either category is predictable or
unpredictable. Do not start, stop, or change medicines based on this app.

The original project CSVs are preserved but are not used by the current
medicine lookup. Interaction partners mentioned in the PDF appear only in
interaction notes; the PDF does not provide complete profiles for them.

The separate `data/verified/` tables define the target schema for records that
have been checked against authoritative sources. They are currently empty.
`requested_scope.csv` is only an inventory of medicine names from the project
brief and is not clinical evidence. See [DATA_QUALITY_REPORT.md](./DATA_QUALITY_REPORT.md),
[PHARMACEUTICAL_VALIDATION_REPORT.md](./PHARMACEUTICAL_VALIDATION_REPORT.md),
and [DATA_SOURCE_ASSESSMENT.md](./DATA_SOURCE_ASSESSMENT.md) for limitations,
source coverage, and remaining review work.

## Run on Windows

1. Install Python 3.10 or later and enable **Add Python to PATH**.
2. Run `setup.bat` once.
3. Run `run_app.bat`.

The root `app.py` is the entry point. Run commands from the project root.

## Run from a terminal

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Test

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## Streamlit Community Cloud

The GitHub repository root must contain `app.py`, `requirements.txt`, `src/`,
and `data/`. Select the repository and branch in Streamlit Community Cloud and
set **Main file path** to `app.py`. No API keys or Streamlit secrets are
required.

Do not commit `.venv/`, credentials, `.streamlit/secrets.toml`, or local
caches. Before making the repository public, confirm that you have permission
to redistribute the supplied CSV datasets; citation alone does not establish
redistribution rights.

## Project files

- `data/antihypertensive_study_reference.json`: the five PDF-based study profiles.
- `data/`: original project CSVs, preserved but not used by the current lookup.
- `data/verified/`: empty evidence-verified schemas and a requested-scope list.
- `src/`: data loading, medicine lookup, interaction matching, and PDF output.
- `tests/`: automated application and data-logic tests.
- `DATA_SOURCE_ASSESSMENT.md`: India-focused review of available public data sources.
- `USER_GUIDE.md`: quick guide for a B.Pharm project demonstration.

## User guide

See [USER_GUIDE.md](./USER_GUIDE.md) for what each app section does and how to
interpret source-table matches.
