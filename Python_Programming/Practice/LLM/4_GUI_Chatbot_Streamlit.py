import streamlit as st
from ollama import chat

st.title("Marvellous Infosystem")
st.header("Marvellous Chatbot")

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are a programming teacher. "
                "Explain concepts in simple language with examples."
            )
        }
    ]

# Display previous conversation
for message in st.session_state.messages:
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept a new question
question = st.chat_input("Ask a question...")

if question:
    # Save and display user's question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate the response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = chat(
                    model="llama3.2:1b",
                    messages=st.session_state.messages
                )

                answer = response.message.content
                st.markdown(answer)

                # Save answer for future questions
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error generating response: {e}")
