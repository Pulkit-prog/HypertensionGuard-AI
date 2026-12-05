# Test results

## Automated validation

Validated in the project virtual environment with Python 3.13 and Streamlit
1.68.0:

- **44 tests passed**
- **0 tests failed**
- The current app's three sections rendered with Streamlit `AppTest`.
- All five PDF-based medicine profiles displayed the requested side-effect,
  ADR, and interaction sections.
- Search is case-insensitive, supports a unique partial name, and does not
  create a profile for an interaction partner or unknown medicine.
- The app explains that the PDF does not classify reactions as predictable or
  unpredictable and that its side-effect and ADR categories may overlap.
- Existing project data, interaction, and PDF-generation unit tests passed.

Additional checks:

- `mypy app.py src\study_reference.py src\text_normalization.py` passed.
- The temporary local Streamlit agent API health check returned `ok`; the app
  loaded with status `ready` and displayed the Enalapril profile and its
  interaction examples.
- The temporary server console showed no app errors or deprecation warnings.

## Command

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

These are software tests only. They do not establish clinical validity or
pharmaceutical accuracy. See `PHARMACEUTICAL_VALIDATION_REPORT.md`.
