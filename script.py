import streamlit as st
from openai import OpenAI
import json
import os

st.set_page_config(
    page_title="עוזר קטו ופליאו",
    page_icon="🥑",
    layout="centered"
)

st.markdown("""
<style>
    .stApp {
        direction: rtl;
        background: linear-gradient(135deg, #f4f9f0 0%, #e8f5e0 100%);
    }
    .stChatMessage {
        text-align: right;
        background-color: white;
        border-radius: 12px;
        padding: 10px;
    }
    h1 {
        color: #3b6d11;
    }
    .stButton button {
        background-color: #ffffff;
        border: 1px solid #97c459;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["api_key"],
)

HISTORY_FILE = "chat_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_history(messages):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

st.markdown("<h1 style='text-align: center;'>🥑 עוזר תזונה - קטו ופליאו</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>השאלה שלכם, התשובה שלנו</p>", unsafe_allow_html=True)
st.write("")

if "messages" not in st.session_state:
    st.session_state.messages = load_history()

if st.button("🗑️ נקה שיחה"):
    st.session_state.messages = []
    save_history([])
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_question = st.chat_input("מה תרצו לשאול?")

if user_question:
    st.session_state.messages.append({"role": "user", "content": user_question})
    with st.chat_message("user"):
        st.write(user_question)

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": "אתה עוזר תזונה שמתמחה בדיאטת קטו ופליאו. תן המלצות מעשיות ופשוטות."}
        ] + st.session_state.messages
    )

    answer = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.write(answer)

    save_history(st.session_state.messages)