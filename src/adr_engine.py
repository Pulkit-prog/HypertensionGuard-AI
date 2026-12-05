def get_adr_records(drug_row, adrs):
    if drug_row is None or adrs.empty or "drug_class" not in adrs.columns:
        return adrs.iloc[0:0].copy()
    drug_class = str(drug_row.get("drug_class", "")).strip().lower()
    result = adrs[adrs["drug_class"].astype(str).str.strip().str.lower() == drug_class].copy()
    return result
