import itertools
import sys
from pathlib import Path

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data_loader import load_all
from src.data_loader import load_verified
from src.data_loader import load_csv
from src.medicine_search import normalize, find_drug
from src.ddi_engine import deduplicate, find_matches
from src.report_generator import build_pdf
from src.ml_models import analytics_summary
from src.study_reference import find_reference_medicine, load_study_reference


DATA = load_all()


def test_original_dataset_counts():
    assert len(DATA["drugs"]) == 21
    assert len(DATA["adrs"]) == 37
    assert len(DATA["ddis"]) == 6
    assert len(DATA["risk"]) == 6
    assert len(DATA["factors"]) == 13


def test_duplicate_names_are_removed():
    assert deduplicate(["Enalapril", "enalapril", "Spironolactone"]) == ["Enalapril", "Spironolactone"]


def test_unknown_medicine_is_not_found():
    assert find_drug("not-a-real-medicine", DATA["drugs"]) is None


def test_partial_and_tolerant_search():
    assert find_drug("enalap", DATA["drugs"]) is not None
    assert find_drug("enalapril", DATA["drugs"]) is not None


def test_ambiguous_search_does_not_choose_a_medicine():
    drugs = pd.DataFrame({"generic_name": ["metoprolol", "metformin"]})
    assert find_drug("met", drugs) is None


def test_misspelling_is_not_silently_fuzzy_matched():
    assert find_drug("enalaprilx", DATA["drugs"]) is None


def test_study_reference_contains_only_the_five_pdf_medicines():
    reference = load_study_reference()
    assert [medicine["drug_name"] for medicine in reference["medicines"]] == [
        "Hydrochlorothiazide",
        "Atenolol",
        "Amlodipine",
        "Enalapril",
        "Losartan",
    ]


def test_study_reference_search_is_case_insensitive_and_rejects_partners():
    medicines = load_study_reference()["medicines"]
    assert find_reference_medicine("ENALAPRIL", medicines)["drug_name"] == "Enalapril"
    assert find_reference_medicine("hydrochlor", medicines)["drug_name"] == "Hydrochlorothiazide"
    assert find_reference_medicine("digoxin", medicines) is None
    assert find_reference_medicine("unknown medicine", medicines) is None


def test_missing_source_dataset_fails_explicitly(monkeypatch, tmp_path):
    import src.data_loader as data_loader

    monkeypatch.setattr(data_loader, "DATA_DIR", tmp_path)
    with pytest.raises(FileNotFoundError, match="Required project data file"):
        load_csv("drugs")


def test_verified_data_is_separate_and_scope_is_unverified():
    verified = load_verified()
    assert verified["medicines"].empty
    assert verified["adrs"].empty
    assert verified["ddis"].empty
    assert verified["references"].empty
    assert len(verified["scope"]) == 64
    assert set(verified["scope"]["evidence_status"]) == {"UNVERIFIED"}


def test_each_pair_is_checked():
    _, pairs, found, unmatched = find_matches(
        ["enalapril", "spironolactone", "ibuprofen", "atenolol"], DATA["ddis"]
    )
    assert len(pairs) == 6
    assert len(found) + len(unmatched) == len(pairs)


def test_known_interaction_is_returned():
    _, _, found, _ = find_matches(["enalapril", "spironolactone"], DATA["ddis"])
    assert len(found) == 1


def test_reverse_pair_is_matched():
    _, _, found, _ = find_matches(["spironolactone", "enalapril"], DATA["ddis"])
    assert len(found) == 1


def test_no_match_is_not_marked_safe():
    _, _, found, unmatched = find_matches(["enalapril", "atenolol"], DATA["ddis"])
    assert found == []
    assert unmatched == [("enalapril", "atenolol")]


def test_ml_suitability_is_explicitly_false():
    result = analytics_summary(*[DATA[k] for k in ["drugs","adrs","ddis","risk","factors"]])
    assert result["suitable"] is False
    assert "no supervised labels" in result["reason"].lower()


def test_pdf_generates_valid_document():
    _, pairs, found, unmatched = find_matches(["enalapril", "spironolactone"], DATA["ddis"])
    drug_rows = [find_drug("enalapril", DATA["drugs"]), find_drug("spironolactone", DATA["drugs"])]
    pdf = build_pdf({"medicines": ["enalapril","spironolactone"], "pairs": pairs,
                     "found": found, "unmatched": unmatched, "drug_rows": drug_rows})
    assert pdf.startswith(b"%PDF")
    assert len(pdf) > 1000


def test_pdf_escapes_source_text_and_renders_adr_records():
    profile = find_drug("enalapril", DATA["drugs"])
    assert profile is not None
    profile = profile.copy()
    profile["contraindications"] = "A & B <not verified>"
    adr = DATA["adrs"].iloc[0].copy()
    pdf = build_pdf(
        {
            "medicines": ["enalapril"],
            "pairs": [],
            "found": [],
            "unmatched": [],
            "drug_rows": [profile],
            "adr_rows": [adr],
        }
    )
    assert pdf.startswith(b"%PDF")
    assert len(pdf) > 1000


def test_app_navigation_exposes_only_reference_lookup_sections():
    at = AppTest.from_file(str(ROOT / "app.py")).run()
    assert not at.exception
    options = [
        "Home",
        "Medicine lookup",
        "About this project",
    ]
    assert at.radio(key="main_navigation").options == options
    assert not at.warning
    at.button(key="goto_medicine_information").click().run()
    assert at.radio(key="main_navigation").value == "Medicine lookup"
    at.radio(key="main_navigation").set_value("About this project").run()
    assert not at.exception


def test_home_shows_profile_cards_with_medicine_classes():
    at = AppTest.from_file(str(ROOT / "app.py")).run()

    assert not at.exception
    headings = [item.value for item in at.subheader]
    captions = [item.value for item in at.caption]
    for medicine in load_study_reference()["medicines"]:
        assert medicine["drug_name"] in headings
        assert medicine["drug_class"] in captions


@pytest.mark.parametrize(
    ("medicine_name", "interaction_partner"),
    [
        ("Hydrochlorothiazide", "Digoxin"),
        ("Atenolol", "Verapamil"),
        ("Amlodipine", "Simvastatin"),
        ("Enalapril", "Potassium supplements or spironolactone"),
        ("Losartan", "NSAIDs"),
    ],
)
def test_lookup_shows_all_requested_categories_for_a_pdf_medicine(
    medicine_name,
    interaction_partner,
):
    at = AppTest.from_file(str(ROOT / "app.py")).run()
    at.radio(key="main_navigation").set_value("Medicine lookup").run()
    at.text_input(key="medicine_search").set_value(medicine_name).run()

    assert not at.exception
    headings = [item.value for item in at.subheader]
    assert medicine_name in headings
    assert "Common side effects" in headings
    assert "Adverse drug reactions (ADRs)" in headings
    assert "Interactions listed in the source" in headings
    markdown = "\n".join(item.value for item in at.markdown)
    assert interaction_partner in markdown
    assert any(
        "does not classify each reaction as predictable or unpredictable"
        in item.value
        for item in at.caption
    )


def test_lookup_rejects_medicines_not_profiled_in_the_pdf():
    at = AppTest.from_file(str(ROOT / "app.py")).run()
    at.radio(key="main_navigation").set_value("Medicine lookup").run()
    at.text_input(key="medicine_search").set_value("digoxin").run()

    assert not at.exception
    assert any("no matching profile" in item.value.lower() for item in at.info)


COMBINATIONS = [
    ["enalapril","ramipril"],
    ["losartan","valsartan","amlodipine"],
    ["enalapril","spironolactone","atenolol","hydrochlorothiazide"],
    ["amlodipine","ibuprofen"],
    ["metformin","losartan"],
    ["atorvastatin","simvastatin"],
    ["hydrochlorothiazide","warfarin"],
    ["atenolol","metoprolol","diltiazem","aspirin"],
    ["unknown medicine","enalapril"],
    ["enalapril","enalapril"],
    ["enalapril","atenolol"],
    ["losartan","NSAIDs"],
    ["hydrochlorothiazide","lithium"],
    ["amlodipine","simvastatin"],
    ["metoprolol","verapamil"],
    ["enalapril","potassium supplements"],
    ["amlodipine","metformin","insulin"],
    ["propranolol","clarithromycin","aspirin"],
    ["ramipril","atorvastatin","clopidogrel"],
    ["spironolactone","potassium supplements","losartan","metformin"],
]


@pytest.mark.parametrize("medicines", COMBINATIONS)
def test_twenty_medicine_scenarios(medicines):
    unique, pairs, found, unmatched = find_matches(medicines, DATA["ddis"])
    assert len(pairs) == len(list(itertools.combinations(unique, 2)))
    assert len(found) + len(unmatched) == len(pairs)
