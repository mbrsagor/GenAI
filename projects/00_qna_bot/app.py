from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")

if "messages" not in st.session_state:
    st.session_state.messages = []
    
# ui
st.subheader("🤖 Global Dynamic Solutions LLC - Chatbot")
st.caption("Ask anything about our company, services, and products.")

for msg in st.session_state.messages:
    st.chat_message(msg.get("role")).markdown(msg.get("content"))


query = st.chat_input("Ask anything ....")
if query:
    st.session_state.messages.append({"role":"user", "content":query})
    st.chat_message("user").markdown(query)
    
    res = llm.invoke(st.session_state.messages)
    st.session_state.messages.append({"role":"ai", "content":res.content})
    st.chat_message("ai").markdown(res.content)
    
    
print(st.session_state.messages)

# history = []
# while True:
#     query = input("Enter your query (or 'exit' to quit): ")
#     if query.lower() == 'exit':
#         break
    
    # history.append({"role": "user", "content": query})
    # res = llm.invoke(history)
    # print(f"AI: {res.content}")
    # history.append({"role": "ai", "content": res.content})
