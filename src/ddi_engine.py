import itertools
import re

import pandas as pd


def normalize(value):
    value = str(value).strip().lower()
    return re.sub(r"[^a-z0-9]+", "", value)


def deduplicate(names):
    seen = set()
    result = []
    for name in names:
        key = normalize(name)
        if key and key not in seen:
            seen.add(key)
            result.append(str(name).strip())
    return result


def pair_match(a, b, row):
    aa, bb = normalize(a), normalize(b)
    ra = normalize(row.get("drug_a", ""))
    rb = normalize(row.get("drug_b", ""))
    if "(group)" in str(row.get("drug_a", "")).lower():
        ra = normalize(str(row.get("drug_a", "")).split("(")[0])
    if "(group)" in str(row.get("drug_b", "")).lower():
        rb = normalize(str(row.get("drug_b", "")).split("(")[0])
    return (ra == aa and rb == bb) or (ra == bb and rb == aa)


def find_matches(medicines, ddis):
    medicines = deduplicate(medicines)
    pairs = list(itertools.combinations(medicines, 2))
    found: list[tuple[str, str, pd.Series]] = []
    unmatched: list[tuple[str, str]] = []
    if ddis.empty:
        unmatched = pairs
        return medicines, pairs, found, unmatched
    for a, b in pairs:
        rows = ddis[ddis.apply(lambda r: pair_match(a, b, r), axis=1)]
        if rows.empty:
            unmatched.append((a, b))
        else:
            for _, row in rows.iterrows():
                found.append((a, b, row))
    return medicines, pairs, found, unmatched
