import streamlit as st
import requests
import time
import json

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="AI QA Automation Suite",
    page_icon="🧪",
    layout="wide"
)

# ---------------- SESSION STATE ---------------- #
if "generated_data" not in st.session_state:
    st.session_state.generated_data = None

if "execution_data" not in st.session_state:
    st.session_state.execution_data = None

# ---------------- SIDEBAR ---------------- #
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    ["Test Generator", "Execution History"]
)

theme_toggle = st.sidebar.toggle("Dark Mode")

# ---------------- THEMING ---------------- #
if theme_toggle:
    bg_color = "#1e1e1e"
    text_color = "white"
    card_color = "#2c2c2c"
else:
    bg_color = "#ffffff"
    text_color = "black"
    card_color = "#f5f5f5"

st.markdown(f"""
<style>
body {{
    background-color: {bg_color};
    color: {text_color};
}}
.section-card {{
    padding: 20px;
    border-radius: 14px;
    background-color: {card_color};
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}}
.status-pass {{ color: #00c853; font-weight: bold; }}
.status-fail {{ color: #d50000; font-weight: bold; }}
.status-skip {{ color: #ff9800; font-weight: bold; }}
.small-muted {{ color: gray; font-size: 14px; }}
</style>
""", unsafe_allow_html=True)

# =========================================================
# ================= TEST GENERATOR PAGE ===================
# =========================================================
if page == "Test Generator":

    st.title("AI-Based Automated Test Case Generator")
    st.markdown("Generate → Save → Execute → Export")

    st.markdown("---")

    # ---------------- INPUT SECTION ---------------- #
    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)

        requirement = st.text_area("Requirement (Natural Language)", height=120)
        url = st.text_input("Target Website URL")

        generate_clicked = st.button("Generate Test Case")

        st.markdown('</div>', unsafe_allow_html=True)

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

        # Save as JSON
        if save_clicked:
            st.download_button(
                label="Download Test Case JSON",
                data=json.dumps(test_case, indent=4),
                file_name="test_case.json",
                mime="application/json"
            )

        # ---------------- EXECUTION ---------------- #
        if execute_clicked:

            progress = st.progress(0)
            status_text = st.empty()

            status_text.text("Initializing execution...")
            time.sleep(0.5)
            progress.progress(20)

            status_text.text("Launching browser...")
            time.sleep(0.5)
            progress.progress(40)

            response = requests.post(
                "http://127.0.0.1:8000/execute",
                json={"text": requirement, "url": url}
            )

            progress.progress(70)
            status_text.text("Finalizing results...")
            time.sleep(0.5)

            if response.status_code == 200:
                st.session_state.execution_data = response.json()
                progress.progress(100)
                status_text.text("Execution completed!")
            else:
                st.error(response.text)

    # ---------------- DISPLAY EXECUTION ---------------- #
    if st.session_state.execution_data:

        exec_data = st.session_state.execution_data
        execution_result = exec_data.get("execution_result", [])

        st.markdown('<div class="section-card">', unsafe_allow_html=True)

        st.subheader("Execution Summary")

        pass_count = sum(1 for s in execution_result if s.get("status") == "PASS")
        fail_count = sum(1 for s in execution_result if s.get("status") == "FAIL")
        skip_count = sum(1 for s in execution_result if s.get("status") == "SKIPPED")

        col1, col2, col3 = st.columns(3)
        col1.metric("Passed", pass_count)
        col2.metric("Failed", fail_count)
        col3.metric("Skipped", skip_count)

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

# =========================================================
# ================= EXECUTION HISTORY =====================
# =========================================================
elif page == "Execution History":

    st.title("Execution History")

    response = requests.get("http://127.0.0.1:8000/history")

    if response.status_code == 200:
        history = response.json()

        if not history:
            st.info("No execution history available.")
        else:
            for record in reversed(history):
                with st.expander(f"{record.get('timestamp')} - {record.get('title')}"):
                    st.write("**Expected:**", record.get("expected"))
                    st.write("**Steps:**", record.get("steps"))
                    st.write("**Execution Result:**", record.get("execution_result"))
    else:
        st.error("Unable to fetch history.")