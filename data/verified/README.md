# Verified-data workflow

These files are the separate, source-checked data store. The CSV headers define
the schema; no clinical records are currently present because the project source
tables do not contain verifiable source URLs or pair-specific evidence.

Only add a clinical record after checking the exact medicine/formulation or
interaction against an authoritative source. Add the source to `references.csv`,
include the relevant section or page, and record the verification date. Use
`VERIFIED` only when the cited statement was checked; otherwise use
`PARTIALLY VERIFIED` or `UNVERIFIED`. Keep unavailable fields blank and explain
them in `missing_information`.

`requested_scope.csv` is only an inventory of medicine names and categories
requested in the project brief. It is not a clinical database and must not be
used to infer a medicine's class, indication, safety, or interactions.
