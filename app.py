import os
import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000/ask")

st.set_page_config(page_title="RAG Document Assistant", page_icon="📄", layout="centered")
st.title("📄 RAG Document Assistant")
st.caption("Ask questions grounded in `data/sample.pdf`.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask a question about the PDF...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents..."):
            try:
                resp = requests.post(
                    BACKEND_URL,
                    json={"question": question},
                    timeout=60,
                )
                resp.raise_for_status()
                data = resp.json()
                answer = data.get("result", "")
                status = data.get("status", "")
                if status and status != "success 200":
                    answer = f"**Status:** {status}\n\n{answer}"
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except requests.RequestException as exc:
                err = f"Failed to reach backend at `{BACKEND_URL}`: {exc}"
                st.error(err)
                st.session_state.messages.append({"role": "assistant", "content": err})