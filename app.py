import streamlit as st
from chatbot import get_questions,get_answer

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(rgba(0, 0, 0, 0.6), rgba(0, 0, 0, 0.6)), url("https://c4.wallpaperflare.com/wallpaper/357/951/753/account-bank-account-banking-business-wallpaper-preview.jpg");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)



st.set_page_config(page_title="Banking Chatbot",page_icon="🏦",layout="centered")

st.title("🏦 Banking Support Chatbot")
st.markdown("Select your query to get instant answer !")

questions = get_questions()
selected_question = st.selectbox("Choose a banking question:",[""]+ questions)

if selected_question:
    response = get_answer(selected_question)
    st.markdown("### 💬Response")
    st.markdown(f"**🧑‍💼 You asked:** {selected_question}")
    st.markdown(f"**🤖 Bot says:** {response}",)


