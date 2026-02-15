import streamlit as st
from utils.ollama_chat import chat_with_ollama
from utils.file_reader import read_file
from utils.web_search import search_web

st.set_page_config(page_title="AI Pro Assistant", layout="wide")

# Animated Background
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }
    @keyframes gradient {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 AI Pro Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

# File Upload
uploaded_file = st.file_uploader("Upload File (PDF, DOCX, TXT)")

if uploaded_file:
    file_content = read_file(uploaded_file)
    st.session_state.messages.append({"role": "user", "content": file_content})

# Internet Search
search_query = st.text_input("Search the Internet")

if search_query:
    search_results = search_web(search_query)
    st.write("🔎 Search Results:")
    st.write(search_results)
    st.session_state.messages.append({"role": "user", "content": search_results})

# Chat Input
user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    response = chat_with_ollama(st.session_state.messages)
    st.session_state.messages.append({"role": "assistant", "content": response})

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

st.markdown("""
<audio autoplay>
  <source src="https://www.soundjay.com/button/sounds/button-3.mp3" type="audio/mp3">
</audio>
""", unsafe_allow_html=True)
