def assess_risk(factors):
    if factors is None or factors.empty:
        return []
    return factors.to_dict("records")
