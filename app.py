import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage
import os
from dotenv import load_dotenv

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
load_dotenv()

llm = ChatOpenAI(temperature=0, model_name="gpt-4o-mini", openai_api_key=OPENAI_API_KEY)

st.title("FakeGPT Chat")

if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content="Eres un asistente útil enfocado en la investigación")]

for msg in st.session_state.messages[1:]:
    with st.chat_message("user" if isinstance(msg, HumanMessage) else "assistant"):
        st.markdown(msg.content)



if prompt:= st.chat_input("Escribe un mensaje"):
    user_msg = HumanMessage(content=prompt)
    st.session_state.messages.append(user_msg)

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        with st.spinner("Pensando..."):
            response = llm(st.session_state.messages)
            message_placeholder.markdown(response.content)

        st.session_state.messages.append(response)
