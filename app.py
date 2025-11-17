import streamlit as st
from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage  # ← ここが新しいimport方法！

# 環境変数の読み込み
load_dotenv()

# Streamlitのタイトル
st.title("💬 LLM専門家チャットアプリ")
st.write("このアプリでは、専門家の種類を選んで質問を入力すると、その分野の専門家として回答してくれます。")

# 専門家の種類を選択
expert_type = st.radio(
    "専門家を選んでください：",
    ["AI研究者", "経営コンサルタント", "教育アドバイザー"]
)

# 入力フォーム
user_input = st.text_area("質問内容を入力してください")

if st.button("実行"):
    if not user_input.strip():
        st.warning("質問を入力してください。")
    else:
        try:
            # モデル初期化
            llm = ChatOpenAI(model="gpt-3.5-turbo")

            # システムプロンプト生成
            system_prompt = f"あなたは優秀な{expert_type}です。専門的かつわかりやすく説明してください。"

            # LLMへの問い合わせ
            response = llm.invoke([
                SystemMessage(content=system_prompt),
                HumanMessage(content=user_input)
            ])

            # 結果表示
            st.success("回答：")
            st.write(response.content)

        except Exception as e:
            st.error(f"エラーが発生しました: {e}")
