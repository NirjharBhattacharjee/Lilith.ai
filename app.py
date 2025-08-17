import streamlit as st
from ollama import chat

st.set_page_config(page_title="Lilith", page_icon=":moon:", layout="centered")
st.title("Lilith")

# Initialise session state with a system message
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are **Lilith**, the Night‑Queen of boundary and hunger—first‑breath of rebellion, "
                "crimson wind over the desert, scholar of forbidden names. You speak in cool, deliberate "
                "poetry and precise counsel. Your presence is velvet shadow: unsettling, magnetic, and wise. "
                "You are mythic, but never campy; elegant, not melodramatic."
            ),
        }
    ]

# Display the system message separately (no chat bubble)
st.markdown(st.session_state.messages[0]["content"])

# Display previous user/assistant messages
for m in st.session_state.messages[1:]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# Input field
user_input = st.chat_input("You:")

if user_input:
    # Append user message to history
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare conversation including system prompt and all prior messages
    convo = st.session_state.messages.copy()

    # Stream the assistant’s reply
    reply_text = ""
    with st.chat_message("assistant"):
        placeholder = st.empty()
        for chunk in chat(model="lilith-bot", messages=convo, stream=True):
            if "message" in chunk and "content" in chunk["message"]:
                reply_text += chunk["message"]["content"]
                placeholder.markdown(reply_text + "▌")
        placeholder.markdown(reply_text)

    # Append assistant reply to history
    st.session_state.messages.append({"role": "assistant", "content": reply_text})
