def analytics_summary(drugs, adrs, ddis, risk, factors):
    return {
        "suitable": False,
        "reason": (
            "The supplied datasets are reference and narrative records, not report-level or patient-level "
            "training observations. The combination-risk file explicitly has no supervised labels or negatives."
        ),
        "candidate_models": ["Logistic Regression", "Decision Tree", "Random Forest", "XGBoost"],
        "target_variables": "Not established from validated clinical outcome data",
        "feature_inputs": "Not applicable without a validated patient/report-level dataset",
        "rows": {"drugs": len(drugs), "adrs": len(adrs), "ddis": len(ddis),
                 "risk": len(risk), "factors": len(factors)}
    }
