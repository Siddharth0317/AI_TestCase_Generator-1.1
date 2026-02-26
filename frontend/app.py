import streamlit as st
import requests

st.set_page_config(page_title="AI Test Case Generator", layout="wide")

st.title("AI-Based Test Case Generator with Selenium Execution")

# ---------------- USER INPUT ---------------- #

requirement = st.text_area("Enter Requirement:", height=120)
url = st.text_input("Enter Website URL (Optional for Execution):")

col1, col2 = st.columns(2)

generate_clicked = col1.button("Generate Test Case")
execute_clicked = col2.button("Execute Test Case")

# ---------------- GENERATE ---------------- #

if generate_clicked:

    if requirement.strip() == "":
        st.error("Please enter a requirement.")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/generate",
                json={"text": requirement}
            )

            if response.status_code == 200:
                data = response.json()

                st.subheader("Predicted Intent")
                st.info(data.get("intent", "Not available"))

                st.subheader("Extracted Entities")
                st.write(data.get("entities", []))

                test_case = data.get("test_case", {})

                st.subheader("Generated Test Case")
                st.write("Title:", test_case.get("title", ""))
                st.write("Expected:", test_case.get("expected", ""))

                st.write("Steps:")
                for step in test_case.get("steps", []):
                    st.write("-", step)

            else:
                st.error(f"Backend Error: {response.text}")

        except Exception as e:
            st.error(f"Connection Error: {e}")


# ---------------- EXECUTE ---------------- #

if execute_clicked:

    if requirement.strip() == "":
        st.error("Please enter a requirement.")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/execute",
                json={"text": requirement, "url": url}
            )

            if response.status_code == 200:
                data = response.json()

                st.subheader("Predicted Intent")
                st.info(data.get("intent", "Not available"))

                st.subheader("Generated Test Case")
                test_case = data.get("test_case", {})

                st.write("Title:", test_case.get("title", ""))
                st.write("Expected:", test_case.get("expected", ""))

                st.write("Steps:")
                for step in test_case.get("steps", []):
                    st.write("-", step)

                # ---- Execution Result ---- #
                execution_result = data.get("execution_result", [])

                st.subheader("Execution Result")

                for step in execution_result:
                    status = step.get("status", "")
                    message = step.get("step", "")

                    if status == "PASS":
                        st.success(f"{message} - PASS")
                    elif status == "FAIL":
                        st.error(f"{message} - FAIL")
                    elif status == "SKIPPED":
                        st.warning(f"{message} - SKIPPED")
                    else:
                        st.write(step)

            else:
                st.error(f"Backend Error: {response.text}")

        except Exception as e:
            st.error(f"Connection Error: {e}")