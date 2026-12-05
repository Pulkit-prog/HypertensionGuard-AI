# India-focused data-source assessment

## Decision

The public sources reviewed do not provide a complete, openly redistributable,
structured dataset for the original request covering 35 antihypertensives,
29 co-medications, and their pairwise interactions. The user has since supplied
`Antihypertensive_Drugs_KD_Tripathi_Reference.pdf`, a two-page study summary
covering five representative antihypertensives and selected interaction
examples. The app now uses only those five profiles and the interaction details
in that PDF; it does not import data from the external databases reviewed below.

The supplied PDF is not an independently verified label or comprehensive
clinical database. Its information is included as study-reference content, not
as verified clinical evidence. The original CSV files remain unchanged and are
not used by the current medicine lookup. The `data/verified/` clinical tables
remain empty; unsupported facts must continue to be shown as unknown.

## Sources reviewed

### CDSCO

The [CDSCO New Drugs page](https://cdsco.gov.in/opencms/opencms/en/Drugs/New-Drugs/)
publishes approval documents and selected safety notices; it is not a complete
machine-readable drug-label or drug-interaction database.

One listed item is titled "Updated Package Insert PI for empagliflozin Tablets
10mg and 25mg based on company Core Data Sheet." Its linked
[document](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2018/UploadAlertsFiles/Empagliflozin.pdf)
is a one-page CDSCO notice, not the full current package insert. It discusses
an update to the empagliflozin insert and refers to 2015-2016 safety material.
It does not provide a current, complete medicine profile or pairwise
interaction records for this project's requested scope. It was not used to
populate clinical data.

### WHO ATC/DDD

The [WHO Collaborating Centre ATC/DDD Index](https://atcddd.fhi.no/atc_ddd_index/)
provides drug classification and defined daily doses. It does not provide the
contraindications, adverse reactions, or pair-specific clinical interaction
evidence this app needs, so it was not treated as a clinical-safety dataset.

### DrugCentral

[DrugCentral](https://drugcentral.org/about) provides structured drug
annotations and adverse-event-reporting signals, and its
[license](https://drugcentral.org/privacy) is CC BY-SA 4.0. Its own description
states that information for drugs approved outside the US is limited and that
regulatory approval cannot be verified. FAERS reports are safety signals, not
proof that a medicine caused an event. Because the project is India-only, this
source was not imported as Indian product information.

### DailyMed and openFDA

[DailyMed's API](https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm)
provides US product-label records. A query returns multiple product-specific
entries for some ingredients and no result for cilnidipine, which is in the
requested scope. These labels therefore cannot stand in for Indian product
labeling.

The [openFDA label API](https://open.fda.gov/apis/drug/label/) reformats
manufacturer-submitted US label information. FDA states that the content has
not been verified by FDA and warns users not to rely on openFDA for medical-care
decisions. It was not imported as a verified clinical dataset.

### Other interaction databases

- The [DrugBank release page](https://go.drugbank.com/releases/latest) states
  that academic dataset downloads are temporarily paused. Its academic terms
  are limited to eligible non-commercial research; it is not available here as
  a usable, redistributable dataset.
- [DDInter's download page](https://ddinter.scbdd.com/download/) lists
  research interaction CSVs. The review did not establish redistribution terms
  for those files or India-specific regulatory coverage. It was not copied
  into the project or treated as an authoritative Indian interaction source.

## Requirements before clinical use

The app records the source PDF filename and page for each included summary. The
PDF cites K.D. Tripathi's *Essentials of Medical Pharmacology* but does not
identify the textbook edition or exact textbook page numbers; the app therefore
does not claim to have checked the textbook itself.

Before using these records for clinical decision support, obtain a current
Indian label for the exact ingredient, formulation, and release type. For each
interaction, require a source that explicitly supports that pair; a missing
entry must remain "unknown," not "safe." Record the source URL,
document/version date, section or page, access date, and evidence status. A
qualified pharmacist should review clinical interpretation and severity
before a record is marked verified.

The practical next source is an authorized Indian formulary or a set of
current Indian product inserts supplied by the institution or a pharmacist.
Confirm permission to reproduce any source text before adding it to a public
repository or Streamlit deployment.

This assessment is not clinical validation. The app remains an educational
prototype and must not be used to guide patient treatment.

## Review date

Sources checked on 2026-12-05.
