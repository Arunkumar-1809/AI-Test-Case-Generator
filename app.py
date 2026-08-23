import io

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from utils.gemini_client import generate_test_cases

load_dotenv()

st.set_page_config(page_title="AI Test Case Generator", page_icon="🧪", layout="wide")

st.title("🧪 AI Test Case Generator")
st.caption("Paste a requirement or user story. Gemini generates structured test cases.")

with st.sidebar:
    st.header("Options")
    test_types = st.multiselect(
        "Test case types",
        options=["Positive", "Negative", "Edge", "Boundary"],
        default=["Positive", "Negative", "Edge"],
    )
    num_cases = st.slider("Number of test cases", min_value=3, max_value=20, value=8)
    st.markdown("---")
    st.markdown(
        "**Setup:** set `GEMINI_API_KEY` in a `.env` file "
        "(see `.env.example`) or in Streamlit secrets."
    )

requirement = st.text_area(
    "Requirement / User Story",
    height=180,
    placeholder=(
        "Example: As a member services rep, I need to update a member's "
        "communication preference (email/SMS/mail) so that outbound "
        "notifications are sent through the correct channel..."
    ),
)

col1, col2 = st.columns([1, 5])
with col1:
    generate_clicked = st.button("Generate Test Cases", type="primary")

if "test_cases_df" not in st.session_state:
    st.session_state.test_cases_df = None

if generate_clicked:
    if not requirement.strip():
        st.warning("Enter a requirement first.")
    elif not test_types:
        st.warning("Select at least one test case type.")
    else:
        with st.spinner("Generating test cases..."):
            try:
                cases = generate_test_cases(requirement, test_types, num_cases)
                df = pd.DataFrame(cases)
                if "steps" in df.columns:
                    df["steps"] = df["steps"].apply(
                        lambda s: "\n".join(
                            f"{i+1}. {step}" for i, step in enumerate(s)
                        )
                        if isinstance(s, list)
                        else s
                    )
                st.session_state.test_cases_df = df
            except Exception as exc:  # noqa: BLE001
                st.error(f"Generation failed: {exc}")

df = st.session_state.test_cases_df
if df is not None:
    st.success(f"Generated {len(df)} test cases.")
    st.dataframe(df, use_container_width=True, hide_index=True)

    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download CSV",
        data=csv_bytes,
        file_name="test_cases.csv",
        mime="text/csv",
    )

    excel_buffer = io.BytesIO()
    df.to_excel(excel_buffer, index=False, sheet_name="Test Cases")
    st.download_button(
        "Download Excel",
        data=excel_buffer.getvalue(),
        file_name="test_cases.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
