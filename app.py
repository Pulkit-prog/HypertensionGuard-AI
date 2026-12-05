import streamlit as st

from src.study_reference import (
    MedicineProfile,
    StudyReference,
    find_reference_medicine,
    load_study_reference,
)


PAGES = ("Home", "Medicine lookup", "About this project")


def _navigate(page: str) -> None:
    st.session_state["main_navigation"] = page


def _render_bullets(items: list[str]) -> None:
    st.markdown("\n".join(f"- {item}" for item in items))


def _render_medicine(profile: MedicineProfile, reference: StudyReference) -> None:
    st.subheader(profile["drug_name"])
    st.caption(f"Drug class: {profile['drug_class']}")

    side_effects_column, adrs_column = st.columns(2, gap="medium")
    with side_effects_column:
        with st.container(border=True):
            st.subheader("Common side effects")
            _render_bullets(profile["side_effects"])

    with adrs_column:
        with st.container(border=True):
            st.subheader("Adverse drug reactions (ADRs)")
            _render_bullets(profile["adrs"])

    with st.container(border=True):
        st.subheader("Interactions listed in the source")
        for interaction in profile["interactions"]:
            st.markdown(f"**{interaction['partner']}:** {interaction['effect']}")

    st.caption(str(reference["classification_note"]))
    st.caption(
        f"Source: {reference['source_title']}, page {profile['source_page']}. "
        "Summary information; not independently clinically verified."
    )


st.set_page_config(
    page_title="HypertensionGuard AI",
    page_icon=":material/health_and_safety:",
    layout="wide",
)

reference = load_study_reference()
medicines = reference["medicines"]
medicine_names = [medicine["drug_name"] for medicine in medicines]
st.session_state.setdefault("main_navigation", PAGES[0])

with st.sidebar:
    st.markdown("## :material/health_and_safety: HypertensionGuard AI")
    st.caption("Antihypertensive medicine information")
    page = st.radio("Navigation", PAGES, key="main_navigation")
    st.divider()
    st.caption("Educational reference only.")

st.title("Antihypertensive medicine reference" if page == "Home" else page)

if page == "Home":
    with st.container(border=True):
        st.subheader("Find information on five medicines")
        st.markdown(
            "Search a medicine to review its reported side effects, adverse drug "
            "reactions, and selected interaction examples."
        )
        st.button(
            "Search a medicine",
            key="goto_medicine_information",
            on_click=_navigate,
            args=("Medicine lookup",),
            type="primary",
            icon=":material/search:",
        )

    st.header("Medicines in this reference")
    profile_grid = st.grid(3, min_column_width=300, gap="medium", border=True)
    for medicine in medicines:
        with profile_grid.cell():
            st.subheader(medicine["drug_name"])
            st.caption(medicine["drug_class"])

    st.caption(
        "Interaction partners appear in interaction notes only; separate profiles "
        "are available for the five medicines listed above."
    )

elif page == "Medicine lookup":
    st.markdown(
        "Search by generic name to review the available medicine profile. "
        "Search is case-insensitive; a unique partial name is accepted."
    )
    query = st.text_input(
        "Medicine name",
        placeholder="For example, enalapril",
        key="medicine_search",
    )
    if query.strip():
        profile = find_reference_medicine(query, medicines)
        if profile is None:
            st.info(
                "No matching profile was found. Available profiles: "
                + ", ".join(medicine_names)
                + ". Medicines mentioned only as interaction partners do not have "
                "separate profiles."
            )
        else:
            _render_medicine(profile, reference)
    else:
        st.caption("Enter a medicine name. Available profiles: " + ", ".join(medicine_names))

elif page == "About this project":
    st.markdown(
        "This educational application provides information for five representative "
        "antihypertensive medicines and selected interaction examples."
    )
    with st.container(border=True):
        st.header("Source and scope")
        st.markdown(str(reference["source_title"]))
        st.markdown(str(reference["source_description"]))
        st.caption(f"Reference pages: {reference['reference_pages']}")

    with st.container(border=True):
        st.header("Interpretation and limitations")
        st.markdown(str(reference["classification_note"]))
        st.markdown(str(reference["interaction_note"]))
        st.markdown(
            "The study reference cites K.D. Tripathi's *Essentials of Medical Pharmacology* but "
            "does not identify the textbook edition or exact textbook page numbers. "
            "The app cites only the supplied reference pages and does not claim independent "
            "verification against the textbook or current prescribing information."
        )
        st.markdown(
            "**Clinical use:** This information is not independently clinically validated "
            "and is not a substitute for professional medical advice. Interaction examples "
            "are not comprehensive; missing information does not establish safety. Do not "
            "start, stop, or change medicines based on this application."
        )
