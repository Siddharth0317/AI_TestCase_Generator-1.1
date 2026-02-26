import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="AI Test Case Generator", layout="wide")

st.title("🤖 AI-Based Automated Test Case Generator")

st.markdown("Enter a software requirement to generate structured test cases.")

text = st.text_area("Requirement Input", height=120)
url = st.text_input("Enter Website URL for Testing (e.g., https://example.com)")

col1, col2 = st.columns(2)

# ---------------- GENERATE ----------------
if col1.button("Generate Test Case"):

    if text.strip() == "":
        st.warning("Please enter a requirement.")
    else:
        response = requests.post(
            "http://127.0.0.1:8000/generate",
            json={"text": text}
        )

        data = response.json()

        st.subheader("🔍 Intent Detection")
        st.success(f"Predicted Intent: {data['intent']}")

        st.subheader("📌 Extracted Entities")

        if data["entities"]:
            df = pd.DataFrame(
                data["entities"].items(),
                columns=["Entity Type", "Value"]
            )
            st.table(df)
        else:
            st.info("No entities detected.")

        st.subheader("🧪 Generated Test Case")

        test_case = data["best_test_case"]

        st.markdown(f"**Title:** {test_case['title']}")

        st.markdown("**Steps:**")
        for i, step in enumerate(test_case["steps"], 1):
            st.write(f"{i}. {step}")

        st.markdown(f"**Expected Result:** {test_case['expected']}")

# ---------------- EXECUTE ----------------
if col2.button("Execute with Selenium"):

    if text.strip() == "":
        st.warning("Please enter a requirement.")
    else:
        response = requests.post(
            "http://127.0.0.1:8000/execute",
            json={"text": text, "url": url}
        )       

        result = response.json()

        st.subheader("🚀 Execution Results")

        for step in result["execution_result"]:
            if step.get("status") == "PASS":
                st.success(f"✔ {step['step']}")
            elif step.get("status") == "SKIPPED":
                st.warning(f"⚠ {step['step']} - Skipped")
            else:
                st.error(f"❌ Error: {step}")