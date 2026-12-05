# Data quality report

## Scope and method

Reviewed every row and column in the five CSVs used by an earlier version of
the root `app.py`. The original CSVs are preserved unchanged but are not used
by the current medicine lookup. This is a structural and internal consistency
audit of the supplied files, not independent clinical validation: the
repository does not include the source document or linked official labels.

## Dataset inventory

| Original file | Rows | Columns | Exact duplicate rows |
|---|---:|---:|---:|
| `A_antihypertensive_drug_information.csv` | 21 | 17 | 0 |
| `B_adverse_drug_reactions.csv` | 37 | 19 | 0 |
| `C_drug_drug_interactions.csv` | 6 | 19 | 0 |
| `D_combination_risk_classification.csv` | 6 | 15 | 0 |
| `E_clinical_risk_factors.csv` | 13 | 10 | 0 |

No exact duplicate rows were found. This does not rule out near-duplicates or
semantically duplicated statements.

## Findings

### Dataset A: medicine information

- The file covers 21 medicines, fewer than the 35 antihypertensive medicines
  listed in the brief. The omitted names are recorded in
  `data/verified/requested_scope.csv`; that file is a review inventory, not
  clinical evidence.
- The `subclass` field is blank or `NR` for 8 records. `contraindications` and
  `metabolism_elimination` are unavailable for all 21 records. `notes` is
  unavailable for 12.
- Indications and several pharmacology, ADR, precaution, and monitoring
  statements are explicitly class-level, but are stored alongside individual
  medicines. They must not be represented as drug- or formulation-specific
  label claims.
- Several subclass assignments are described as inferred by exclusion or
  external classification; beta-blocker selectivity is not established by the
  source. Formulation and release type are not represented.
- Source citations are shorthand identifiers/page numbers rather than source
  URLs or complete bibliographic records. A few mechanism statements are
  flagged by the source itself as garbled or editorially interpreted.

### Dataset B: adverse drug reactions

- 36 of 37 records are labelled class-level. One record (B37) is a single
  amlodipine mention, not evidence that the reaction is causally established.
- Severity is unreported for all 37 records. Frequencies are not consistently
  supported by denominators; isolated words such as “rare” or “common” do not
  establish a quantified incidence.
- Nine records have no resolved-reference text. The remaining citations lack
  direct source URLs in this dataset.
- B37 describes periorbital oedema, while other amlodipine/class entries
  describe peripheral oedema. The supplied material does not resolve whether
  these are intended as the same event.
- Several records repeat broad general risk-factor language rather than
  reaction-specific evidence.

### Dataset C: drug interactions

- The six rows are document-listed examples, not a comprehensive interaction
  reference. The data explicitly says the mechanisms are proposed/unverified
  or that pair-specific evidence is absent.
- Severity is unreported for all six pairs. No pair has a specific primary
  label, study, or guideline URL in the table; the cited general DDI review is
  not pair-specific evidence.
- Monitoring and management fields are missing for some pairs or are only
  general class-level statements.
- At least one partner is a group (`potassium supplements`, `NSAIDs`) rather
  than a single ingredient; formulation, dose, and duration are not captured.
- The source material hedges its interaction statements. The app must present
  these as unverified source-table matches, not verified clinical conclusions.

### Dataset D: combination risk

- The six rows are positive-only document listings. They include no negative
  examples, no supported severity labels, and all are explicitly unsuitable
  as supervised-learning labels.
- Source pages are supplied, but no pair-specific sources or URLs are.

### Dataset E: clinical factors

- All 13 records are descriptive mentions. None contains a validated patient
  threshold, clinical measurement, or model-ready observation.
- References are shorthand citations/pages; no source URLs are included.

## Application and provenance issues observed in the original app

- The original loader silently returns an empty dataframe when a required CSV
  is missing. This can look like valid empty results instead of a visible
  configuration error.
- Medicine search used fuzzy matching that could silently select a different
  medicine for a misspelling.
- ADR lookup returns class-matched statements; it cannot establish a
  medicine-specific adverse reaction.
- The interaction matcher can only search the six supplied rows; an unmatched
  pair means “not found here,” not “safe.”
- There are duplicate project copies in the workspace. The root `app.py` and
  root `data/` are the documented deployment entry point; the nested copy may
  become stale.
- The app had more navigation destinations and charts than the brief requests,
  used inline CSS, and emitted `use_container_width` deprecation warnings.

## Corrections and additions

- No original CSV data was changed or deleted.
- No clinical statement was promoted to independently verified. The current
  lookup structures only the content of the user-provided study-reference PDF.
- Added a separate, empty schema for source-verified medicine, ADR, interaction,
  and reference records under `data/verified/`.
- Added a requested-scope inventory with all 35 antihypertensive names and 29
  co-medication names from the brief. Every entry is explicitly `UNVERIFIED`.
- Scoped the current app to three sections and the five antihypertensive
  profiles in the supplied PDF. The original CSV-based features are no longer
  used by the current lookup.
- Medicine search accepts case-insensitive exact names and unique partial
  names from the PDF; it does not fuzzy-match misspellings or treat interaction
  partners as fully profiled medicines.
- Updated PDF output to label the evidence status and safely render source text.
- Removed unused chart dependency and deprecated Streamlit width arguments.

## Remaining work

The original source document and complete bibliography are needed to resolve
page citations and internal source conflicts. Each drug/formulation and each
interaction needs independent review against an authoritative, accessible
source before any record can be marked `VERIFIED`. Dataset redistribution
rights also remain to be confirmed before a public deployment.
