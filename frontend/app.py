import streamlit as st
import requests
import time

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="AI QA Automation Tool",
    page_icon="🧪",
    layout="wide"
)

# ---------------- SESSION STATE INIT ---------------- #
if "generated_data" not in st.session_state:
    st.session_state.generated_data = None

if "execution_data" not in st.session_state:
    st.session_state.execution_data = None


# ---------------- STYLING ---------------- #
st.markdown("""
<style>
.main-title {
    font-size: 34px;
    font-weight: 700;
    color: #1f4e79;
}
.section-card {
    padding: 20px;
    border-radius: 12px;
    background-color: #f8f9fa;
    box-shadow: 0px 2px 6px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}
.status-pass { color: green; font-weight: bold; }
.status-fail { color: red; font-weight: bold; }
.status-skip { color: orange; font-weight: bold; }
.small-muted { color: gray; font-size: 14px; }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #
st.markdown('<div class="main-title">AI-Based Automated Test Case Generator</div>', unsafe_allow_html=True)
st.markdown('<div class="small-muted">Generate → Save → Execute → Export</div>', unsafe_allow_html=True)
st.markdown("---")

# ---------------- INPUT SECTION ---------------- #
with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    requirement = st.text_area("Requirement (Natural Language)", height=120)
    url = st.text_input("Target Website URL")

    generate_clicked = st.button("Generate Test Case")

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

# ---------------- GENERATE ---------------- #
if generate_clicked:

    if not requirement.strip():
        st.error("Please enter a requirement.")
    else:
        response = requests.post(
            "http://127.0.0.1:8000/generate",
            json={"text": requirement}
        )

        if response.status_code == 200:
            st.session_state.generated_data = response.json()
            st.session_state.execution_data = None
        else:
            st.error(response.text)

# ---------------- DISPLAY GENERATED ---------------- #
if st.session_state.generated_data:

    data = st.session_state.generated_data
    test_case = data.get("test_case", {})

    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    st.subheader("Generated Test Case")
    st.write("**Intent:**", data.get("intent"))
    st.write("**Title:**", test_case.get("title"))
    st.write("**Expected:**", test_case.get("expected"))

    st.write("**Steps:**")
    for idx, step in enumerate(test_case.get("steps", []), 1):
        st.write(f"{idx}. {step}")

    col1, col2 = st.columns(2)

    save_clicked = col1.button("Save Test Case")
    execute_clicked = col2.button("Execute Test Case")

    st.markdown('</div>', unsafe_allow_html=True)

    # Save Test Case as JSON
    if save_clicked:
        st.download_button(
            label="Download Test Case JSON",
            data=str(test_case),
            file_name="test_case.json",
            mime="application/json"
        )

    # Execute
    if execute_clicked:
        start_time = time.time()

        response = requests.post(
            "http://127.0.0.1:8000/execute",
            json={"text": requirement, "url": url}
        )

        if response.status_code == 200:
            st.session_state.execution_data = response.json()
            st.session_state.execution_data["time"] = round(time.time() - start_time, 2)
        else:
            st.error(response.text)


# ---------------- DISPLAY EXECUTION ---------------- #
if st.session_state.execution_data:

    exec_data = st.session_state.execution_data
    execution_result = exec_data.get("execution_result", [])
    total_time = exec_data.get("time", 0)

    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    st.subheader("Execution Summary")

    pass_count = sum(1 for s in execution_result if s.get("status") == "PASS")
    fail_count = sum(1 for s in execution_result if s.get("status") == "FAIL")
    skip_count = sum(1 for s in execution_result if s.get("status") == "SKIPPED")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Passed", pass_count)
    col2.metric("Failed", fail_count)
    col3.metric("Skipped", skip_count)
    col4.metric("Time (s)", total_time)

    st.markdown("---")
    st.subheader("Execution Details")

    for step in execution_result:
        status = step.get("status", "")
        message = step.get("step", "")

        if status == "PASS":
            st.markdown(f"<div class='status-pass'>✔ {message}</div>", unsafe_allow_html=True)
        elif status == "FAIL":
            st.markdown(f"<div class='status-fail'>✖ {message}</div>", unsafe_allow_html=True)
        elif status == "SKIPPED":
            st.markdown(f"<div class='status-skip'>⚠ {message}</div>", unsafe_allow_html=True)

    st.markdown("---")

    # Export Execution Report
    export_clicked = st.button("Export Execution Report (PDF)")

    if export_clicked:
        response = requests.post(
            "http://127.0.0.1:8000/export",
            json={"text": requirement, "url": url}
        )

        if response.status_code == 200:
            st.download_button(
                label="Download PDF Report",
                data=response.content,
                file_name="Execution_Report.pdf",
                mime="application/pdf"
            )
        else:
            st.error("Export failed.")

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown('<div class="small-muted">AI QA Automation Tool | Final Year Project</div>', unsafe_allow_html=True)