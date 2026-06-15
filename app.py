import streamlit as st
import datetime
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="NEXUS Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp{
    background-color:black;
}

/* Title */
h1{
    color:white;
    text-align:center;
}

/* Chat Input */
.stChatInput input{
    background-color:#1a1a1a;
    color:white;
}

/* Button */
.stButton button{
    background-color:red;
    color:white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🤖 NEXUS Chatbot")

# ---------------- CLEAR CHAT ----------------
if st.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ---------------- SESSION ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- KNOWLEDGE ----------------
data = {
    "hi": "Hello! Welcome to NEXUS Chatbot.",
    "hello": "Hi there!",
    "how are you": "I am fine. Thanks for asking.",
    "who are you": "I am NEXUS Chatbot.",
    "who created you": "I was created by Akhil.",
    "what is your name": "My name is NEXUS 1.0.",
    "good morning": "Good Morning! Have a great day.",
    "good night": "Good Night! Sleep well.",
    "bye": "Good Bye!"
}

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the Python programmer wear glasses? Because they couldn't C.",
    "Why don't scientists trust atoms? Because they make up everything.",
    "Why was the computer cold? It left its Windows open."
]

quotes = [
    "Believe you can and you're halfway there.",
    "Dream big and dare to fail.",
    "Success is the sum of small efforts repeated daily.",
    "Stay hungry, stay foolish.",
    "The future depends on what you do today."
]

# ---------------- DISPLAY CHAT ----------------
for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.markdown(
            f"""
            <div style="text-align:right; margin:10px;">
                <span style="
                    background:white;
                    color:red;
                    padding:12px 18px;
                    border-radius:15px;
                    display:inline-block;
                    max-width:70%;
                    font-weight:bold;
                ">
                {msg["content"]}
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f"""
            <div style="text-align:left; margin:10px;">
                <span style="
                    background:white;
                    color:red;
                    padding:12px 18px;
                    border-radius:15px;
                    display:inline-block;
                    max-width:70%;
                    font-weight:bold;
                ">
                🤖 {msg["content"]}
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------- INPUT ----------------
user_input = st.chat_input("Type your message...")

if user_input:

    # Save User Message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    user = user_input.lower().strip()

    # ---------------- BOT LOGIC ----------------

    if user in data:
        bot_reply = data[user]

    elif "joke" in user:
        bot_reply = random.choice(jokes)

    elif "quote" in user:
        bot_reply = random.choice(quotes)

    elif "time" in user:
        bot_reply = datetime.datetime.now().strftime(
            "%d-%m-%Y %I:%M:%S %p"
        )

    elif "calculate" in user:
        try:
            expression = user.replace(
                "calculate", ""
            ).strip()

            result = eval(expression)

            bot_reply = f"Result = {result}"

        except:
            bot_reply = "Invalid expression."

    elif user == "exit":
        bot_reply = "Chat ended. Have a nice day!"

    else:
        bot_reply = (
            "Sorry, I don't understand that. "
            "Try asking for a joke, quote, time, or calculation."
        )

    # Save Bot Message
    st.session_state.messages.append(
        {"role": "bot", "content": bot_reply}
    )

    st.rerun()