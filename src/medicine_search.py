import pandas as pd

from src.text_normalization import normalize


def safe_text(value: object) -> str:
    text = str(value).strip()
    if not text or text.lower() in {
        "nr",
        "nan",
        "none",
        "not stated",
        "none listed",
        "none visible",
        "not available",
    }:
        return "Not reported in the supplied source"
    return text


def drug_names(drugs: pd.DataFrame) -> list[str]:
    if drugs.empty or "generic_name" not in drugs.columns:
        return []
    names: dict[str, str] = {}
    for value in drugs["generic_name"]:
        name = str(value).strip()
        key = normalize(name)
        if key:
            names.setdefault(key, name)
    return sorted(names.values(), key=str.casefold)


def find_drug(query: str, drugs: pd.DataFrame) -> pd.Series | None:
    names = drug_names(drugs)
    if not query or not names:
        return None
    q = normalize(query)
    if not q:
        return None

    normalized_names = drugs["generic_name"].map(normalize)
    exact = drugs[normalized_names == q]
    if len(exact) == 1:
        return exact.iloc[0]
    if len(exact) > 1:
        return None

    partial_keys = {normalize(name) for name in names if q in normalize(name)}
    if len(partial_keys) != 1:
        return None

    matches = drugs[normalized_names == next(iter(partial_keys))]
    return matches.iloc[0] if len(matches) == 1 else None
