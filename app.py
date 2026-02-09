import streamlit as st
import requests
import uuid

st.set_page_config(page_title="NUTECH AI Assistant", page_icon="🎓")

st.title("🎓 NUTECH Student Support AI")
st.caption("Ask me about admissions, fees, hostels, or campus life at NUTECH.")

# Initialize Session ID if not present
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# Initialize Message History for UI
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Type your question here..."):
    # Add user message to UI
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call the FastAPI Backend
    try:
        with st.spinner("Thinking..."):
            response = requests.post(
                "http://localhost:8000/chat",
                json={"session_id": st.session_state.session_id, "message": prompt}
            )
            data = response.json()
            answer = data["response"]

        # Add Assistant message to UI
        with st.chat_message("assistant"):
            st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
        
    except Exception as e:
        st.error(f"Could not connect to the backend. Is main.py running? Error: {e}")