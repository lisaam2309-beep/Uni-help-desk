import streamlit as st

import config
from llm import ask_llm
from rag import load_resources, search

st.set_page_config(page_title="University Help Desk", page_icon="🎓")
st.title("🎓 University Help Desk")
st.caption("Ask about university policies. Each question is answered on its own.")

_, chunks, _ = load_resources()
with st.sidebar:
    st.header("Documents covered")
    for name in sorted({c["source"] for c in chunks}):
        st.write("📄", name)


def answer(question):
    hits = search(question)
    if not hits:
        return config.NOT_FOUND, []
    reply = ask_llm(question, hits)
    normal = reply.replace("’", "'").lower()
    if not reply or config.NOT_FOUND.lower() in normal:
        return config.NOT_FOUND, []
    return reply, sorted({h["source"] for h in hits})


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["text"])
        if message["role"] == "assistant":
            st.caption("Source: " + (", ".join(message["sources"]) or "none"))


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Type your question", max_chars=500)
if question:
    user_message = {"role": "user", "text": question}
    show(user_message)
    try:
        with st.spinner("Searching the policies..."):
            text, sources = answer(question)
    except Exception as error:
        print(error)
        st.error("The help desk couldn't answer just now. Please try again shortly.")
    else:
        reply = {"role": "assistant", "text": text, "sources": sources}
        show(reply)
        st.session_state.messages += [user_message, reply]
