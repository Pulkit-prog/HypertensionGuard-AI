# Pharmaceutical validation report

## Current status

**Clinical validation is incomplete.** The current app contains five medicine
summaries and selected interaction examples structured from the user-provided
two-page study-reference PDF. These entries have not been independently checked
against an official label, regulatory source, or primary clinical reference.
The PDF cites K.D. Tripathi's *Essentials of Medical Pharmacology* but does not
identify the textbook edition or exact textbook pages. The separate
`data/verified/` tables remain empty.

This report distinguishes application tests from pharmaceutical verification.
Passing software tests does not establish clinical accuracy or clinical safety.
The original project CSVs remain preserved but are not used by the current
medicine lookup.

## Records reviewed

- Medicine source records: 21 (source-derived; not independently validated)
- ADR source records: 37 (36 class-level, one single-drug mention; not
  independently validated)
- Interaction source records: 6 (unverified document-listed examples)
- Combination-risk records: 6 (positive-only; not valid supervised labels)
- Clinical-factor records: 13 (descriptive; no validated thresholds)
- Requested antihypertensive scope: 35 names (inventory only)
- Requested co-medication scope: 29 names (inventory only)
- Current lookup profiles: 5, from the supplied study-reference PDF only
- Verified references entered in the new reference database: 0

## Sources

Public source availability was reviewed separately and is documented in
[DATA_SOURCE_ASSESSMENT.md](./DATA_SOURCE_ASSESSMENT.md). The current lookup
uses the provided PDF as a study reference only; it does not claim that the
PDF's statements were checked against the cited textbook or other clinical
sources. Citations appearing in the original source CSVs (including shorthand
identifiers, page numbers, and some bibliographic titles) remain unverified
project provenance.

## Corrections and unresolved evidence

- Original CSVs were preserved unchanged.
- The current medicine lookup is limited to five profiles and their listed
  interactions from the provided PDF.
- The UI labels the PDF's “common side effects” and “important ADRs” separately
  and does not infer a predictable/unpredictable classification that the PDF
  does not provide.
- The PDF-based study summaries are explicitly described as not independently
  clinically verified.
- No severity category (`LOW`, `MODERATE`, or `HIGH`) was assigned to an
  interaction. The supplied interactions do not support those classifications.
- No incidence percentages, patient-risk scores, treatment advice, or new
  drug-specific claims were generated.
- Unresolved items include missing contraindications and formulation details,
  class-level information displayed beside individual drugs, conflicting
  oedema descriptions, source wording flagged as garbled, missing direct URLs,
  and all six interaction records lacking pair-specific evidence.

## Software validation

Software validation passed separately: 44 automated tests passed and type
checking passed. The temporary Streamlit agent-API check returned `ready` and
displayed the Enalapril profile with all requested sections. These checks cover
app behavior only and are not a substitute for pharmacist review.

## Required manual review before clinical use

1. Obtain and check the original document and full bibliography.
2. Verify each medicine and formulation against current official prescribing
   information for the intended jurisdiction.
3. Verify each ADR's wording, seriousness, frequency, and causality using the
   relevant label or pharmacovigilance evidence.
4. Verify each interaction with pair-specific authoritative evidence and
   document patient context, monitoring, and management limits.
5. Have a qualified pharmacist review each record and approve evidence labels.
6. Confirm dataset licensing/redistribution rights before public deployment.

Until those steps are complete, this remains an educational, source-review
prototype and must not be used to guide patient treatment.
