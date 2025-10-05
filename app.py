import streamlit as st
import requests

# === CONFIG ===
API_KEY = "AIzaSyAlL9EOkUevXTJOaT3CZkqr14Hb9yGRSLo"
MODEL = "gemini-2.5-flash"  # kamu sudah cek ini tersedia tadi

# === FUNGSI PANGGIL API ===
def chat_with_gemini(message, history):
    url = f"https://generativelanguage.googleapis.com/v1/models/{MODEL}:generateContent?key={API_KEY}"
    headers = {"Content-Type": "application/json"}
    data = {
        "contents": [
            {"role": "user", "parts": [{"text": msg}]} for msg in history + [message]
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        return response.json()["candidates"][0]["content"]["parts"][0]["text"]
    else:
        return f"❌ Error {response.status_code}: {response.text}"

# === UI ===
st.set_page_config(page_title="TOKA", page_icon="🤖", layout="centered")
st.title("🤖 TOKA")
st.caption("Selamat datang di TOKA, TOKA adalah AI yang dibuat oleh kohelet sebagai mahasiswa UDINUS")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# tampilkan chat history
for sender, msg in st.session_state.chat_history:
    with st.chat_message(sender):
        st.markdown(msg)

# input user
prompt = st.chat_input("Ketik pesanmu di sini...")

if prompt:
    # tampilkan pesan user
    st.chat_message("user").markdown(prompt)
    st.session_state.chat_history.append(("user", prompt))

    # panggil API Gemini
    with st.spinner("TOKA sedang mengetik..."):
        reply = chat_with_gemini(prompt, [m for _, m in st.session_state.chat_history])

    # tampilkan balasan Gemini
    st.chat_message("assistant").markdown(reply)
    st.session_state.chat_history.append(("assistant", reply))
