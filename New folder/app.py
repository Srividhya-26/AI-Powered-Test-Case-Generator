import streamlit as st
from nlp_module import extract_requirements
from genai_module import generate_test_scenarios, generate_bdd
from report_generator import generate_csv, generate_pdf

st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 AI-Powered Test Case Generator")
st.write("Generate Test Scenarios, BDD Scenarios, CSV and PDF Reports")

requirement = st.text_area(
    "Enter Software Requirement",
    height=150,
    placeholder="Example: If a service crashes, then it should restart within 10 seconds."
)

if st.button("Generate Test Cases"):

    if requirement.strip() == "":
        st.warning("Please enter a requirement.")
    else:

        extracted = extract_requirements(requirement)

        st.subheader("📌 Extracted Requirement")

        st.write(f"**Actor:** {extracted['actor']}")
        st.write(f"**Action:** {extracted['action']}")
        st.write(f"**Condition:** {extracted['condition']}")
        st.write(f"**Outcome:** {extracted['outcome']}")

        st.subheader("🧪 Test Scenarios")

        scenarios = generate_test_scenarios(requirement)

        st.text_area(
            "Generated Test Scenarios",
            scenarios,
            height=250
        )

        st.subheader("📖 BDD Scenario")

        bdd = generate_bdd(requirement)

        st.text_area(
            "Generated BDD",
            bdd,
            height=250
        )

        report_data = [{
            "requirement": requirement,
            "actor": extracted["actor"],
            "action": extracted["action"],
            "condition": extracted["condition"],
            "outcome": extracted["outcome"],
            "bdd": bdd
        }]

        generate_csv(report_data)
        generate_pdf(report_data)

        st.success("✅ CSV and PDF reports generated successfully!")

        st.write("Files saved:")
        st.code("generated_report.csv")
        st.code("generated_report.pdf")