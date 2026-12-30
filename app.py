
import streamlit as st

from main import generate_answer


# PAGE CONFIGURATION

st.set_page_config(
    page_title="NITW AI Assistant",
    page_icon="🎓",
    layout="wide"
)


# CUSTOM CSS

st.markdown("""
<style>

.stApp {
    background: #0b1120;
    color: white;
}

.main-title {
    font-size: 36px;
    font-weight: 700;
    color: #a78bfa;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
}

[data-testid="stChatMessage"] {
    background-color: #172238;
    border-radius: 12px;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)


# INITIALISE CHAT MEMORY

if "messages" not in st.session_state:
    st.session_state.messages = []


# SIDEBAR

with st.sidebar:

    st.title("🎓 NITW AI")

    st.caption("Campus Intelligence")

    st.divider()

    st.subheader("About")

    st.write(
        "Your AI-powered NIT Warangal "
        "student assistant."
    )

    st.divider()

    st.success("Knowledge Base Connected")

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()


# HEADER

st.markdown(
    '<div class="main-title">NIT Warangal AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask questions. Explore your campus knowledge.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# DISPLAY PREVIOUS MESSAGES

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# USER INPUT

question = st.chat_input(
    "Ask anything about NIT Warangal..."
)


if question:

    # Display user message

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)


    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base..."):

            try:

                answer = generate_answer(question)

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )
