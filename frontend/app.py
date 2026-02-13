import streamlit as st
import requests

st.title("AI Test Case Generator")

text = st.text_area("Enter requirement")

if st.button("Generate"):

    response = requests.post(
        "http://127.0.0.1:8000/generate",
        json={"text": text}
    )

    data = response.json()

    st.write("### Intent:", data["intent"])
    st.write("### Entities:", data["entities"])
    st.write("### Test Case:")
    st.write(data["test_case"])

if st.button("Execute Test"):

    response = requests.post(
        "http://127.0.0.1:8000/execute",
        json={"text": text}
    )

    result = response.json()

    st.write("### Execution Result")
    st.write(result["execution_result"])