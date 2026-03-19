import streamlit as st
import requests

if "history" not in st.session_state:
    st.session_state.history = []

API_URL = "http://127.0.0.1:8000/diagnose"

st.set_page_config(page_title="AI Pipeline Assistant", layout="centered")

st.title("🚀 AI Pipeline Troubleshooting Assistant")

st.markdown("### 💡 Try examples:")
st.write("- spark executor lost")
st.write("- delta schema mismatch")
st.write("- kafka offset error")

query = st.text_input("Enter your pipeline issue:")

if st.button("Diagnose"):

    if not query:
        st.warning("Please enter a query")
    else:
        with st.spinner("Analyzing..."):

            response = requests.post(API_URL, json={"query": query})

            if response.status_code == 200:
                data = response.json()

                diagnosis = data["diagnosis"]

                st.session_state.history.append(query)

                # Handle structured JSON
                if isinstance(diagnosis, dict):

                    st.subheader("🧠 Root Cause")
                    st.write(diagnosis.get("root_cause", "N/A"))

                    st.subheader("🔧 Recommended Fixes")
                    fixes = diagnosis.get("recommended_fixes", [])

                    for fix in fixes:
                        st.write(f"- {fix}")

                else:
                    st.write(diagnosis)

            else:
                st.error("API error")


st.markdown("### 🕘 Previous Queries")

for q in st.session_state.history[-5:]:
    st.write(f"- {q}")


st.markdown("---")
st.markdown("Built with ❤️ using RAG + FAISS + FastAPI")