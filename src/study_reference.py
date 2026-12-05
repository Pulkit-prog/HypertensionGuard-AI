import json
from pathlib import Path
from typing import TypedDict, cast

from src.text_normalization import normalize


class DrugInteraction(TypedDict):
    partner: str
    effect: str


class MedicineProfile(TypedDict):
    drug_name: str
    drug_class: str
    side_effects: list[str]
    adrs: list[str]
    interactions: list[DrugInteraction]
    source_page: str


class StudyReference(TypedDict):
    source_title: str
    source_description: str
    reference_pages: str
    classification_note: str
    interaction_note: str
    medicines: list[MedicineProfile]


REFERENCE_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "antihypertensive_study_reference.json"
)


def load_study_reference() -> StudyReference:
    document = json.loads(REFERENCE_PATH.read_text(encoding="utf-8"))
    if not isinstance(document, dict):
        raise ValueError(f"Study reference must contain a JSON object: {REFERENCE_PATH}")

    medicines = document.get("medicines")
    if not isinstance(medicines, list) or not medicines:
        raise ValueError(f"Study reference has no medicine profiles: {REFERENCE_PATH}")

    required_fields = {
        "drug_name",
        "drug_class",
        "side_effects",
        "adrs",
        "interactions",
        "source_page",
    }
    seen_names: set[str] = set()
    for index, medicine in enumerate(medicines, start=1):
        if not isinstance(medicine, dict) or not required_fields.issubset(medicine):
            raise ValueError(
                f"Medicine profile {index} is missing required fields: {REFERENCE_PATH}"
            )
        name = medicine["drug_name"]
        if not isinstance(name, str) or not name.strip():
            raise ValueError(
                f"Medicine profile {index} has an invalid drug name: {REFERENCE_PATH}"
            )
        key = normalize(name)
        if key in seen_names:
            raise ValueError(f"Duplicate medicine name {name!r}: {REFERENCE_PATH}")
        seen_names.add(key)

        for field in ("side_effects", "adrs", "interactions"):
            if not isinstance(medicine[field], list):
                raise ValueError(
                    f"Medicine profile {name!r} has an invalid {field} field: "
                    f"{REFERENCE_PATH}"
                )
        if any(
            not isinstance(item, dict)
            or not isinstance(item.get("partner"), str)
            or not isinstance(item.get("effect"), str)
            for item in medicine["interactions"]
        ):
            raise ValueError(
                f"Medicine profile {name!r} has an invalid interaction: {REFERENCE_PATH}"
            )

    top_level_fields = {
        "source_title",
        "source_description",
        "reference_pages",
        "classification_note",
        "interaction_note",
    }
    if not top_level_fields.issubset(document):
        raise ValueError(f"Study reference metadata is incomplete: {REFERENCE_PATH}")

    return cast(StudyReference, document)


def find_reference_medicine(
    query: str,
    medicines: list[MedicineProfile],
) -> MedicineProfile | None:
    normalized_query = normalize(query)
    if not normalized_query:
        return None

    exact_matches = [
        medicine
        for medicine in medicines
        if normalize(medicine["drug_name"]) == normalized_query
    ]
    if len(exact_matches) == 1:
        return exact_matches[0]
    if exact_matches:
        return None

    partial_matches = [
        medicine
        for medicine in medicines
        if normalized_query in normalize(medicine["drug_name"])
    ]
    return partial_matches[0] if len(partial_matches) == 1 else None
