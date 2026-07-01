import streamlit as st
import requests

st.set_page_config(
    page_title="RAG Document Chat",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# タイトル
# -----------------------------
st.title("🤖 RAG Document Chat")

# -----------------------------
# サイドバー
# -----------------------------
with st.sidebar:
    st.header("📂 PDF管理")

    uploaded_file = st.file_uploader(
        "PDFをアップロード",
        type=["pdf"]
    )

    st.divider()

    st.subheader("アップロード済み")

    st.write("manual.pdf")
    st.write("rules.pdf")

# -----------------------------
# チャット画面
# -----------------------------
st.header("💬 AIチャット")

question = st.text_input(
    "質問を入力してください"
)

send = st.button("送信")

st.divider()

st.header("🤖 AI回答")

if send:

    response = requests.post(

        "http://backend:8000/chat",

        json={
            "question": question
        }

    )

    answer = response.json()["answer"]

    st.success(answer)

else:

    st.info("質問を入力してください。")

st.divider()

st.header("📜 チャット履歴")

st.write("返品できますか？")
st.write("営業時間は？")
st.write("送料はいくらですか？")