import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from business_info import info

st.title("Asistente Tienda Online")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "first_message" not in st.session_state:
    st.session_state.first_message = True

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if st.session_state.first_message:
    with st.chat_message("assistant"):
        st.markdown("Hola, ¿cómo puedo ayudarte?")
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Hola, ¿cómo puedo ayudarte?"
        })
        st.session_state.first_message = False

if "ollama" not in st.session_state:

    template = """
Answer the question below in Spanish.

Here is the business information:
{business_info}

{context}

Question: {question}

Answer:
"""

    model = OllamaLLM(model="llama3")
    prompt_template = ChatPromptTemplate.from_template(template)
    chain = prompt_template | model
    st.session_state.ollama = chain
    st.session_state.context = ""

if prompt := st.chat_input("¿Cómo puedo ayudarte?"):

    with st.chat_message("user"):
        st.markdown(prompt)
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

    result = st.session_state.ollama.invoke({
        "business_info": info,
        "context": st.session_state.context,
        "question": prompt
    })

    with st.chat_message("assistant"):
        st.markdown(result)
        st.session_state.messages.append({
            "role": "assistant",
            "content": result
        })

    st.session_state.context += f"You: {prompt}\nBot: {result}\n"
