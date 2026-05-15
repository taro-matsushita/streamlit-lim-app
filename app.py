from dotenv import load_dotenv
import os

load_dotenv()

import streamlit as st

from openai import OpenAI


st.title("limのサンプルアプリ")

st.write("##### チャットアプリ")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで回答が出力されます。")

selected_item = st.radio(
    "動作モードを選択してください。",
    ["健康に関する質問", "教育に関する質問"]
)

st.divider()

input_message = st.text_input(label="質問内容を入力してください。")


if st.button("実行"):
    st.divider()

    if selected_item == "健康に関する質問":
        system_message = "あなたは健康に関するアドバイザーです。安全なアドバイスを提供してください。"
    else:
        system_message = "あなたは教育に関するアドバイザーです。安全なアドバイスを提供してください。"

    if input_message:
        client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        
        first_completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": input_message}
            ],
            temperature=0.5
        )
        if first_completion.choices:
            answer = first_completion.choices[0].message.content
            st.write(answer)
    else:
        st.error("質問内容となるテキストを入力してから「実行」ボタンを押してください。")

