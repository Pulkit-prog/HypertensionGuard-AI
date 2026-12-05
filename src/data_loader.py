from pathlib import Path

import pandas as pd

APP_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = APP_DIR / "data"

FILES = {
    "drugs": "A_antihypertensive_drug_information.csv",
    "adrs": "B_adverse_drug_reactions.csv",
    "ddis": "C_drug_drug_interactions.csv",
    "risk": "D_combination_risk_classification.csv",
    "factors": "E_clinical_risk_factors.csv",
}

REQUIRED_COLUMNS = {
    "drugs": {"generic_name", "drug_class"},
    "adrs": {"record_id", "drug_class", "adverse_drug_reaction"},
    "ddis": {"ddi_id", "drug_a", "drug_b"},
    "risk": {"combo_id", "drug_a", "drug_b"},
    "factors": {"factor_id", "risk_factor"},
}


VERIFIED_FILES = {
    "medicines": "medicine_profiles.csv",
    "adrs": "adrs.csv",
    "ddis": "interactions.csv",
    "references": "references.csv",
    "scope": "requested_scope.csv",
}

VERIFIED_REQUIRED_COLUMNS = {
    "medicines": {"medicine_id", "generic_name", "source_ids", "evidence_status"},
    "adrs": {"adr_id", "adverse_reaction", "source_ids", "evidence_status"},
    "ddis": {"interaction_id", "drug_a", "drug_b", "source_ids", "evidence_status"},
    "references": {"source_id", "source_organisation", "title", "url", "evidence_status"},
    "scope": {"scope_type", "requested_category", "generic_name", "evidence_status"},
}


def _read_csv(path: Path) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Required project data file was not found: {path}")
    return pd.read_csv(path, encoding="utf-8-sig", dtype=str, keep_default_na=False)


def load_csv(key: str) -> pd.DataFrame:
    if key not in FILES:
        raise KeyError(f"Unknown source dataset key: {key}")

    path = DATA_DIR / FILES[key]
    frame = _read_csv(path)
    missing_columns = REQUIRED_COLUMNS[key] - set(frame.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Dataset {path.name} is missing required columns: {missing}")
    return frame


def load_all() -> dict[str, pd.DataFrame]:
    return {key: load_csv(key) for key in FILES}


def load_verified() -> dict[str, pd.DataFrame]:
    verified_dir = DATA_DIR / "verified"
    records = {}
    for key, filename in VERIFIED_FILES.items():
        path = verified_dir / filename
        frame = _read_csv(path)
        missing_columns = VERIFIED_REQUIRED_COLUMNS[key] - set(frame.columns)
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError(f"Verified-data file {path.name} is missing required columns: {missing}")
        records[key] = frame
    return records
