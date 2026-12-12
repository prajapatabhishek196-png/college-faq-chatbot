import json
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="College FAQ Chatbot", page_icon="🎓")
st.title("College FAQ Chatbot")
st.write("A simple FAQ assistant that finds answers from a local knowledge base.")

faq_path = Path(__file__).parent / "data" / "faqs.json"
with faq_path.open(encoding="utf-8") as f:
    faqs = json.load(f)

def find_answer(question):
    words = set(question.lower().replace("?", "").replace(".", "").split())
    best_item, best_score = None, 0
    for item in faqs:
        keywords = set(item["keywords"])
        score = len(words & keywords)
        if score > best_score:
            best_item, best_score = item, score
    if best_item and best_score:
        return best_item["answer"]
    return ("I couldn't find a matching FAQ. Please contact your college office "
            "for the most accurate information.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask about admissions, fees, exams, attendance...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    answer = find_answer(prompt)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)

with st.sidebar:
    st.subheader("Example questions")
    for item in faqs:
        st.write("• " + item["question"])
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

st.caption("Demo chatbot with sample FAQs. Confirm official college information with the relevant office.")
